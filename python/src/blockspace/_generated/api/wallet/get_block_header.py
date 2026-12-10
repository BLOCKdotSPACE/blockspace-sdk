from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.block_header_read import BlockHeaderRead
from ...models.error import Error
from ...models.get_block_header_chain import (
    GetBlockHeaderChain,
)
from ...models.network import Network
from ...types import Response


def _get_kwargs(
    chain: GetBlockHeaderChain,
    network: Network,
    height: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/wallet/headers/{height}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            height=quote(str(height), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BlockHeaderRead | Error | None:
    if response.status_code == 200:
        response_200 = BlockHeaderRead.from_dict(response.json())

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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())

        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BlockHeaderRead | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetBlockHeaderChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[BlockHeaderRead | Error]:
    """Get a block header

     The header at one height. On mainnet it answers 501 `not_available` for now.

    Args:
        chain (GetBlockHeaderChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlockHeaderRead | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        height=height,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetBlockHeaderChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> BlockHeaderRead | Error | None:
    """Get a block header

     The header at one height. On mainnet it answers 501 `not_available` for now.

    Args:
        chain (GetBlockHeaderChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlockHeaderRead | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        height=height,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetBlockHeaderChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[BlockHeaderRead | Error]:
    """Get a block header

     The header at one height. On mainnet it answers 501 `not_available` for now.

    Args:
        chain (GetBlockHeaderChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlockHeaderRead | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        height=height,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetBlockHeaderChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> BlockHeaderRead | Error | None:
    """Get a block header

     The header at one height. On mainnet it answers 501 `not_available` for now.

    Args:
        chain (GetBlockHeaderChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlockHeaderRead | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            height=height,
            client=client,
        )
    ).parsed
