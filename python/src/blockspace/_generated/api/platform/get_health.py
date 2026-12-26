from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.health import Health
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/health",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Health | None:
    if response.status_code == 200:
        response_200 = Health.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Health]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Health]:
    """Platform health

     Status of every capability on every network. `unavailable` means the
    capability is not offered there (for example `inscribe` on mainnet);
    `down` means its upstream is not answering; `degraded` means it answers
    with errors, a request of that capability was refused with
    `503 upstream_unavailable` in the last five minutes, or (wallet) most
    of its reads are not available on that network yet. Upstream names and
    addresses are never shown.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Health]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | Health | None:
    """Platform health

     Status of every capability on every network. `unavailable` means the
    capability is not offered there (for example `inscribe` on mainnet);
    `down` means its upstream is not answering; `degraded` means it answers
    with errors, a request of that capability was refused with
    `503 upstream_unavailable` in the last five minutes, or (wallet) most
    of its reads are not available on that network yet. Upstream names and
    addresses are never shown.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Health
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Health]:
    """Platform health

     Status of every capability on every network. `unavailable` means the
    capability is not offered there (for example `inscribe` on mainnet);
    `down` means its upstream is not answering; `degraded` means it answers
    with errors, a request of that capability was refused with
    `503 upstream_unavailable` in the last five minutes, or (wallet) most
    of its reads are not available on that network yet. Upstream names and
    addresses are never shown.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Health]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | Health | None:
    """Platform health

     Status of every capability on every network. `unavailable` means the
    capability is not offered there (for example `inscribe` on mainnet);
    `down` means its upstream is not answering; `degraded` means it answers
    with errors, a request of that capability was refused with
    `503 upstream_unavailable` in the last five minutes, or (wallet) most
    of its reads are not available on that network yet. Upstream names and
    addresses are never shown.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Health
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
