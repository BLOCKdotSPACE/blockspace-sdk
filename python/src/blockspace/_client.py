"""The hand-written layer over the generated client (blockspace._generated).

    client = Client("https://api.block.space", key="bs_sec_...")
    page = client.btc.mainnet.chain.list_blocks(limit=10)
    for block in client.btc.mainnet.chain.list_blocks.iter(limit=100):
        ...

It picks the network (there is no default), sends the key and the optional
bearer token, retries `202 resolving` answers after their Retry-After within a
bound, follows `next` for paging, and turns every error answer into
BlockspaceError.
"""

from __future__ import annotations

import importlib
import inspect
import time
from collections.abc import Callable, Iterator
from typing import TYPE_CHECKING, Any

from ._errors import BlockspaceError, ResolvingTimeout
from ._generated.client import Client as _HttpClient
from ._generated.types import Response
from ._operations import OPERATIONS, Op

if TYPE_CHECKING:
    from ._psbt import PsbtPlan

NETWORKS = ("mainnet", "testnet4", "signet")
CHAINS = ("btc",)
KEY_HEADER = "X-Blockspace-Key"


class Client:
    """Entry point. `key` is a publishable (bs_pub_) or secret (bs_sec_) API key.

    `user_token` is sent as `Authorization: Bearer` on the routes that take one:
    the end user's token on `inscribe`, a staff developer's Authentik token on
    `/v1/keys`. Per user, prefer `client.with_user_token(token)`.

    A read that answers `202 resolving` is retried after its Retry-After, for
    at most `max_resolve_wait` seconds in all; then ResolvingTimeout is raised.
    """

    def __init__(
        self,
        base_url: str,
        key: str | None = None,
        *,
        user_token: str | None = None,
        timeout: float = 30.0,
        max_resolve_wait: float = 60.0,
        sleep: Callable[[float], None] = time.sleep,
        httpx_args: dict[str, Any] | None = None,
    ) -> None:
        import httpx

        headers = {KEY_HEADER: key} if key else {}
        self._base_url = base_url
        self._key = key
        self._timeout = timeout
        self._httpx_args = httpx_args

        def http(extra: dict[str, str]) -> _HttpClient:
            return _HttpClient(
                base_url=base_url,
                headers={**headers, **extra},
                timeout=httpx.Timeout(timeout),
                httpx_args=httpx_args or {},
            )

        self._http = http({})
        self._bearer_http = http({"Authorization": f"Bearer {user_token}"}) if user_token else None
        self.max_resolve_wait = max_resolve_wait
        self._sleep = sleep
        self.platform = Group(self, "platform", None, None)

    def with_user_token(self, user_token: str) -> Client:
        """A client like this one that acts for another end user."""
        return Client(
            self._base_url,
            self._key,
            user_token=user_token,
            timeout=self._timeout,
            max_resolve_wait=self.max_resolve_wait,
            sleep=self._sleep,
            httpx_args=self._httpx_args,
        )

    @property
    def btc(self) -> Chain:
        return Chain(self, "btc")

    def close(self) -> None:
        for http in (self._http, self._bearer_http):
            if http is not None:
                http.get_httpx_client().close()

    def __enter__(self) -> Client:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    # -- the one request path every operation takes ------------------------

    def _call(self, op: Op, name: str, chain: str | None, network: str | None, kwargs: dict[str, Any]) -> Any:
        module = _module(op, name)
        http = self._http_for(op)
        if "body" in kwargs:
            kwargs["body"] = _as_model(module.sync_detailed, kwargs["body"])
        if chain is not None:
            kwargs = {"chain": chain, "network": network, **kwargs}
        return self._resolve(lambda: module.sync_detailed(client=http, **kwargs))

    def _follow(self, op: Op, name: str, next_path: str) -> Any:
        module = _module(op, name)
        http = self._http_for(op)
        # The generated module's own parser, so a followed page is the same model type.
        return self._resolve(
            lambda: module._build_response(client=http, response=http.get_httpx_client().get(next_path))
        )

    def _http_for(self, op: Op) -> _HttpClient:
        return self._bearer_http if op.bearer and self._bearer_http is not None else self._http

    def _resolve(self, send: Callable[[], Response[Any]]) -> Any:
        waited = 0.0
        while True:
            response = send()
            status = int(response.status_code)
            if status != 202:
                break
            retry_after = _retry_after(response)
            if waited + retry_after > self.max_resolve_wait:
                raise ResolvingTimeout(response, waited)
            self._sleep(retry_after)
            waited += retry_after
        if status >= 400:
            raise BlockspaceError.from_response(response)
        return response.parsed


class Chain:
    def __init__(self, client: Client, chain: str) -> None:
        self._client = client
        self._chain = chain

    @property
    def mainnet(self) -> Network:
        return Network(self._client, self._chain, "mainnet")

    @property
    def testnet4(self) -> Network:
        return Network(self._client, self._chain, "testnet4")

    @property
    def signet(self) -> Network:
        return Network(self._client, self._chain, "signet")

    def network(self, name: str) -> Network:
        """The network by name, for code that reads it from configuration."""
        if name not in NETWORKS:
            raise ValueError(f"unknown network {name!r}; one of {', '.join(NETWORKS)}")
        return Network(self._client, self._chain, name)


class Network:
    """One `<chain>/<network>`: its capabilities are attributes (chain,
    analytics, wallet, fees, psbt, broadcast and, on test networks, inscribe)."""

    def __init__(self, client: Client, chain: str, network: str) -> None:
        self._client = client
        self.chain_name = chain
        self.name = network

    def __getattr__(self, group: str) -> Group:
        if group.startswith("_") or not any(o.group == group and o.scoped for o in OPERATIONS.values()):
            raise AttributeError(group)
        if self.name == "mainnet" and all(o.test_only for o in OPERATIONS.values() if o.group == group):
            raise AttributeError(f"{group} is not offered on mainnet (test networks only)")
        return Group(self._client, group, self.chain_name, self.name)

    def __repr__(self) -> str:
        return f"<blockspace {self.chain_name}/{self.name}>"

    def psbt_plan(self, request: Any) -> PsbtPlan:
        """Build unsigned inscription PSBTs (see PsbtPlan)."""
        from ._psbt import PsbtPlan

        return PsbtPlan(self, self.psbt.build_inscription_psbts(body=request))


class Group:
    def __init__(self, client: Client, group: str, chain: str | None, network: str | None) -> None:
        self._client = client
        self._group = group
        self._chain = chain
        self._network = network

    def __getattr__(self, name: str) -> Operation:
        op = OPERATIONS.get(name)
        if op is None or op.group != self._group or op.scoped != (self._chain is not None):
            raise AttributeError(f"{self._group} has no operation {name!r}")
        if op.test_only and self._network == "mainnet":
            raise AttributeError(f"{name} is not offered on mainnet (test networks only)")
        return Operation(self._client, op, name, self._chain, self._network)

    def __dir__(self) -> list[str]:
        return [n for n, o in OPERATIONS.items() if o.group == self._group and o.scoped == (self._chain is not None)]


class Operation:
    """One operation. Call it for one answer; `.iter()` on list routes yields
    the items of every page, following `next` until it is null."""

    def __init__(self, client: Client, op: Op, name: str, chain: str | None, network: str | None) -> None:
        self._client = client
        self._op = op
        self._name = name
        self._chain = chain
        self._network = network

    def __call__(self, **kwargs: Any) -> Any:
        return self._client._call(self._op, self._name, self._chain, self._network, kwargs)

    def pages(self, **kwargs: Any) -> Iterator[Any]:
        if not self._op.paged:
            raise TypeError(f"{self._name} does not return pages")
        page = self(**kwargs)
        while True:
            yield page
            nxt = page.next_
            if not isinstance(nxt, str) or not nxt:
                return
            page = self._client._follow(self._op, self._name, nxt)

    def iter(self, **kwargs: Any) -> Iterator[Any]:
        for page in self.pages(**kwargs):
            yield from page.data

    @property
    def __doc__(self) -> str | None:  # type: ignore[override]
        doc: str | None = _module(self._op, self._name).sync_detailed.__doc__
        return doc


def _module(op: Op, name: str) -> Any:
    return importlib.import_module(f"blockspace._generated.api.{op.group}.{name}")


def _as_model(fn: Callable[..., Any], body: Any) -> Any:
    """Accept a plain dict where the generated function wants its model."""
    if not isinstance(body, dict):
        return body
    model = inspect.signature(fn).parameters["body"].annotation
    if isinstance(model, str):
        model = fn.__globals__[model]
    return model.from_dict(body) if hasattr(model, "from_dict") else body


def _retry_after(response: Response[Any]) -> float:
    raw = response.headers.get("Retry-After")
    try:
        return max(float(raw), 0.0) if raw is not None else 1.0
    except ValueError:
        return 1.0


