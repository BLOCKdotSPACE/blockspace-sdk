from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.brc_20_token_read import Brc20TokenRead
from ...models.error import Error
from ...models.get_brc_20_token_chain import (
    GetBrc20TokenChain,
)
from ...models.network import Network
from ...types import Response


def _get_kwargs(
    chain: GetBrc20TokenChain,
    network: Network,
    tick: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/brc20/tokens/{tick}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            tick=quote(str(tick), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Brc20TokenRead | Error | None:
    if response.status_code == 200:
        response_200 = Brc20TokenRead.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Brc20TokenRead | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetBrc20TokenChain,
    network: Network,
    tick: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Brc20TokenRead | Error]:
    """Get a BRC-20 token

     One tick, case-insensitive.

    Args:
        chain (GetBrc20TokenChain):
        network (Network): A Bitcoin network.
        tick (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Brc20TokenRead | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        tick=tick,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetBrc20TokenChain,
    network: Network,
    tick: str,
    *,
    client: AuthenticatedClient | Client,
) -> Brc20TokenRead | Error | None:
    """Get a BRC-20 token

     One tick, case-insensitive.

    Args:
        chain (GetBrc20TokenChain):
        network (Network): A Bitcoin network.
        tick (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Brc20TokenRead | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        tick=tick,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetBrc20TokenChain,
    network: Network,
    tick: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Brc20TokenRead | Error]:
    """Get a BRC-20 token

     One tick, case-insensitive.

    Args:
        chain (GetBrc20TokenChain):
        network (Network): A Bitcoin network.
        tick (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Brc20TokenRead | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        tick=tick,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetBrc20TokenChain,
    network: Network,
    tick: str,
    *,
    client: AuthenticatedClient | Client,
) -> Brc20TokenRead | Error | None:
    """Get a BRC-20 token

     One tick, case-insensitive.

    Args:
        chain (GetBrc20TokenChain):
        network (Network): A Bitcoin network.
        tick (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Brc20TokenRead | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            tick=tick,
            client=client,
        )
    ).parsed
