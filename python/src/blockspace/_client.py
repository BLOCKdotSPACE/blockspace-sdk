"""The hand-written layer over the generated client (blockspace._generated).

    client = Client("https://api.block.space", key="bs_sec_...")
    page = client.btc.mainnet.chain.list_blocks(limit=10)
    for block in client.btc.mainnet.chain.list_blocks.iter(limit=100):
        ...

It picks the network (there is no default), sends the key and the bearer
token only to the routes that take them, retries `202 resolving` answers after
their Retry-After within a bound, follows `next` for paging, and turns every
error answer into BlockspaceError. The attributes are dynamic at runtime;
their types come from the generated `_surface` Protocols.
"""

from __future__ import annotations

import importlib
import inspect
import time
from collections.abc import Callable, Iterator
from typing import TYPE_CHECKING, Any, Literal, NamedTuple, cast, overload

import httpx

from ._errors import BlockspaceError, ResolvingTimeout, parse_retry_after
from ._generated.client import Client as _HttpClient
from ._operations import OPERATIONS, Op

if TYPE_CHECKING:
    from ._psbt import PsbtPlan
    from ._surface import NetworkApi, PlatformGroup, TestNetworkApi

NETWORKS = ("mainnet", "testnet4", "signet")
KEY_HEADER = "X-Blockspace-Key"
# A 202 is retried at least a second apart and at most this many times, on top
# of the max_resolve_wait bound, whatever Retry-After says.
MIN_RESOLVE_SLEEP = 1.0
MAX_RESOLVE_ATTEMPTS = 30


class ResponseInfo(NamedTuple):
    """Status and headers of a successful answer, for `Client(on_response=...)`."""

    status: int
    headers: httpx.Headers
    request_id: str | None


class Client:
    """Entry point. `key` is a publishable (bs_pub_) or secret (bs_sec_) API key
    (legacy bs_pk_ / bs_sk_ keys still work).

    `user_token`: the end user's token, sent as `Authorization: Bearer` on
    `inscribe` routes (per user, prefer `client.with_user_token(token)`).
    `staff_token`: a staff developer's Authentik token, sent only on `/v1/keys`.

    A read that answers `202 resolving` is retried after its Retry-After, for
    at most `max_resolve_wait` seconds in all; then ResolvingTimeout is raised.
    `on_response`: called with a ResponseInfo (status, headers, request_id) for
    each successful answer.
    The client is synchronous; close it (or use it as a context manager).
    """

    def __init__(
        self,
        base_url: str,
        key: str | None = None,
        *,
        user_token: str | None = None,
        staff_token: str | None = None,
        timeout: float = 30.0,
        max_resolve_wait: float = 60.0,
        sleep: Callable[[float], None] = time.sleep,
        httpx_args: dict[str, Any] | None = None,
        on_response: Callable[[ResponseInfo], None] | None = None,
    ) -> None:
        self._base_url = base_url
        self._key = key
        self._tokens = {"user": user_token, "staff": staff_token}
        self._timeout = timeout
        self._httpx_args = httpx_args
        self._clients: dict[tuple[bool, str | None], _HttpClient] = {}
        self.max_resolve_wait = max_resolve_wait
        self._sleep = sleep
        self._on_response = on_response

    def __repr__(self) -> str:
        return f"<blockspace.Client {self._base_url}>"  # never the key or a token

    @property
    def platform(self) -> PlatformGroup:
        """Contract, health and API keys (no network)."""
        return cast("PlatformGroup", Group(self, "platform", None, None))

    def with_user_token(self, user_token: str) -> Client:
        """A client like this one that acts for another end user (its own connections; close it)."""
        return Client(
            self._base_url,
            self._key,
            user_token=user_token,
            staff_token=self._tokens["staff"],
            timeout=self._timeout,
            max_resolve_wait=self.max_resolve_wait,
            sleep=self._sleep,
            httpx_args=self._httpx_args,
            on_response=self._on_response,
        )

    @property
    def btc(self) -> Chain:
        return Chain(self, "btc")

    def close(self) -> None:
        for http in self._clients.values():
            http.get_httpx_client().close()
        self._clients.clear()

    def __enter__(self) -> Client:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    # -- the one request path every operation takes ------------------------

    def _call(self, op: Op, chain: str | None, network: str | None, kwargs: dict[str, Any]) -> Any:
        module = _module(op)
        http = self._http_for(op)
        if "body" in kwargs:
            kwargs["body"] = _as_model(module.sync_detailed, kwargs["body"])
        if chain is not None:
            kwargs = {"chain": chain, "network": network, **kwargs}
        request = module._get_kwargs(**kwargs)
        return self._resolve(module, http, lambda: http.get_httpx_client().request(**request))

    def _follow(self, op: Op, next_path: str) -> Any:
        # `next` is a path on this API; anything else (another host, a scheme)
        # would carry the key there, so it is refused.
        if not next_path.startswith("/") or next_path.startswith("//"):
            raise BlockspaceError(0, "invalid_next", f"refusing to follow next={next_path[:100]!r}: not a path")
        module = _module(op)
        http = self._http_for(op)
        return self._resolve(module, http, lambda: http.get_httpx_client().get(next_path))

    def _http_for(self, op: Op) -> _HttpClient:
        """One generated client per credential set, so each route gets only its own."""
        token = self._tokens[op.bearer] if op.bearer else None
        slot = (op.keyed and self._key is not None, op.bearer if token else None)
        if slot not in self._clients:
            headers = {}
            if slot[0]:
                headers[KEY_HEADER] = cast(str, self._key)
            if token:
                headers["Authorization"] = f"Bearer {token}"
            args = dict(self._httpx_args or {})  # the generated client never follows redirects
            self._clients[slot] = _HttpClient(
                base_url=self._base_url, headers=headers, timeout=httpx.Timeout(self._timeout), httpx_args=args
            )
        return self._clients[slot]

    def _resolve(self, module: Any, http: _HttpClient, send: Callable[[], httpx.Response]) -> Any:
        """Send (the generated module's own request), retry 202s, raise on anything
        but 2xx, then parse with the generated module's own parser."""
        waited = 0.0
        for _ in range(MAX_RESOLVE_ATTEMPTS):
            response = send()
            status = response.status_code
            if status != 202:
                if not 200 <= status < 300:
                    raise BlockspaceError.from_response(response)
                try:
                    parsed = module._build_response(client=http, response=response).parsed
                except (ValueError, KeyError, TypeError) as e:
                    raise BlockspaceError(
                        status, "invalid_response", f"the answer does not match the contract: {e}",
                        response.headers.get("X-Request-Id"),
                    ) from e
                if self._on_response is not None:
                    self._on_response(ResponseInfo(status, response.headers, response.headers.get("X-Request-Id")))
                return parsed
            wait = max(parse_retry_after(response.headers.get("Retry-After")) or 0.0, MIN_RESOLVE_SLEEP)
            if waited + wait > self.max_resolve_wait:
                raise ResolvingTimeout(response, waited)
            self._sleep(wait)
            waited += wait
        raise ResolvingTimeout(response, waited)


class Chain:
    def __init__(self, client: Client, chain: str) -> None:
        self._client = client
        self._chain = chain

    @property
    def mainnet(self) -> NetworkApi:
        return cast("NetworkApi", Network(self._client, self._chain, "mainnet"))

    @property
    def testnet4(self) -> TestNetworkApi:
        return cast("TestNetworkApi", Network(self._client, self._chain, "testnet4"))

    @property
    def signet(self) -> TestNetworkApi:
        return cast("TestNetworkApi", Network(self._client, self._chain, "signet"))

    @overload
    def network(self, name: Literal["testnet4", "signet"]) -> TestNetworkApi: ...
    @overload
    def network(self, name: str) -> NetworkApi: ...
    def network(self, name: str) -> NetworkApi:
        """The network by name, for code that reads it from configuration."""
        if name not in NETWORKS:
            raise ValueError(f"unknown network {name!r}; one of {', '.join(NETWORKS)}")
        return cast("NetworkApi", Network(self._client, self._chain, name))


class Network:
    """One `<chain>/<network>`: its capabilities are attributes (chain,
    analytics, wallet, fees, psbt, broadcast and, on test networks, inscribe)."""

    def __init__(self, client: Client, chain: str, network: str) -> None:
        self._client = client
        self.chain_name = chain
        self.name = network

    def __getattr__(self, group: str) -> Group:
        ops = [o for o in OPERATIONS.values() if o.group == group and o.scoped]
        if group.startswith("_") or not ops:
            raise AttributeError(group)
        if self.name == "mainnet" and all(o.test_only for o in ops):
            raise AttributeError(f"{group} is not offered on mainnet (test networks only)")
        return Group(self._client, group, self.chain_name, self.name)

    def __repr__(self) -> str:
        return f"<blockspace {self.chain_name}/{self.name}>"

    def psbt_plan(self, request: Any) -> PsbtPlan:
        """Build unsigned inscription PSBTs (see PsbtPlan)."""
        from ._psbt import PsbtPlan

        return PsbtPlan(cast("NetworkApi", self), self.psbt.build_inscription_psbts(body=request))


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
        return Operation(self._client, op, self._chain, self._network)

    def __dir__(self) -> list[str]:
        return [n for n, o in OPERATIONS.items() if o.group == self._group and o.scoped == (self._chain is not None)]


class Operation:
    """One operation. Call it for one answer; on list routes `.pages()` yields
    every page and `.iter()` every item, following `next` until it is null."""

    def __init__(self, client: Client, op: Op, chain: str | None, network: str | None) -> None:
        self._client = client
        self._op = op
        self._chain = chain
        self._network = network

    def __call__(self, **kwargs: Any) -> Any:
        return self._client._call(self._op, self._chain, self._network, kwargs)

    def pages(self, **kwargs: Any) -> Iterator[Any]:
        if not self._op.paged:
            raise TypeError(f"{self._op.module} does not return pages")
        page = self(**kwargs)
        seen: set[str] = set()
        while True:
            yield page
            nxt = page.next_
            if not isinstance(nxt, str) or not nxt:
                return
            if nxt in seen:
                raise BlockspaceError(0, "invalid_next", f"the server repeated next={nxt[:100]!r}")
            seen.add(nxt)
            page = self._client._follow(self._op, nxt)

    def iter(self, **kwargs: Any) -> Iterator[Any]:
        for page in self.pages(**kwargs):
            yield from page.data

    @property
    def __doc__(self) -> str | None:  # type: ignore[override]
        doc: str | None = _module(self._op).sync_detailed.__doc__
        return doc


def _module(op: Op) -> Any:
    return importlib.import_module(f"blockspace._generated.api.{op.group}.{op.module}")


def _as_model(fn: Callable[..., Any], body: Any) -> Any:
    """Accept a plain dict where the generated function wants its model."""
    if not isinstance(body, dict):
        return body
    model = inspect.signature(fn).parameters["body"].annotation
    if isinstance(model, str):
        model = fn.__globals__[model]
    return model.from_dict(body) if hasattr(model, "from_dict") else body
