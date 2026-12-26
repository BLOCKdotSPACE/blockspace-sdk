"""Mainnet is read-only in every test tier.

`install()` wraps httpx's send for the whole test process, so every request
(the SDK's, a helper's, a hand-made client's) passes `check` first. A request
whose path names mainnet may only read: GET or HEAD, or the one POST that
reads (`…/wallet/outpoints`). Anything else (psbt, broadcast, a future write)
is refused before it leaves the process, and recorded, so the session fails
even if a test swallows the exception (tests/conftest.py).
"""

from __future__ import annotations

import re
from typing import Any

import httpx

# The only POST on a mainnet path that reads: checking outpoints changes nothing
# (matched at the end, so a gateway under a path prefix still passes it).
READ_POSTS = re.compile(r"/v1/[a-z0-9]+/mainnet/wallet/outpoints$")

violations: list[str] = []


class MainnetWriteBlocked(Exception):
    """A test tried to write to mainnet."""


def check(request: httpx.Request) -> None:
    path = request.url.path
    if "mainnet" not in (segment.lower() for segment in path.split("/")):
        return
    method = request.method.upper()
    if method in ("GET", "HEAD") or (method == "POST" and READ_POSTS.search(path)):
        return
    message = f"{method} {path}: mainnet is read-only in every test tier"
    violations.append(message)
    raise MainnetWriteBlocked(message)


def install() -> None:
    if getattr(httpx.Client.send, "_mainnet_guard", False):
        return
    sync_send, async_send = httpx.Client.send, httpx.AsyncClient.send

    def send(self: httpx.Client, request: httpx.Request, **kwargs: Any) -> httpx.Response:
        check(request)
        return sync_send(self, request, **kwargs)

    async def asend(self: httpx.AsyncClient, request: httpx.Request, **kwargs: Any) -> httpx.Response:
        check(request)
        return await async_send(self, request, **kwargs)

    send._mainnet_guard = True  # type: ignore[attr-defined]
    httpx.Client.send = send  # type: ignore[method-assign]
    httpx.AsyncClient.send = asend  # type: ignore[method-assign]
