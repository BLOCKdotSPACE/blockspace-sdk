from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.blockspace_block_detail_read import BlockspaceBlockDetailRead
from ...models.error import Error
from ...models.get_blockspace_block_chain import (
    GetBlockspaceBlockChain,
)
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import Response


def _get_kwargs(
    chain: GetBlockspaceBlockChain,
    network: Network,
    height: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/blocks/{height}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            height=quote(str(height), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BlockspaceBlockDetailRead | Error | Resolving | None:
    if response.status_code == 200:
        response_200 = BlockspaceBlockDetailRead.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Resolving.from_dict(response.json())

        return response_202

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
) -> Response[BlockspaceBlockDetailRead | Error | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetBlockspaceBlockChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[BlockspaceBlockDetailRead | Error | Resolving]:
    """Get a block's attribution

     One block from the books: its bytes, the protocols and the top tokens that claimed them. Analytics
    come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetBlockspaceBlockChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlockspaceBlockDetailRead | Error | Resolving]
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
    chain: GetBlockspaceBlockChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> BlockspaceBlockDetailRead | Error | Resolving | None:
    """Get a block's attribution

     One block from the books: its bytes, the protocols and the top tokens that claimed them. Analytics
    come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetBlockspaceBlockChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlockspaceBlockDetailRead | Error | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        height=height,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetBlockspaceBlockChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[BlockspaceBlockDetailRead | Error | Resolving]:
    """Get a block's attribution

     One block from the books: its bytes, the protocols and the top tokens that claimed them. Analytics
    come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetBlockspaceBlockChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BlockspaceBlockDetailRead | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        height=height,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetBlockspaceBlockChain,
    network: Network,
    height: int,
    *,
    client: AuthenticatedClient | Client,
) -> BlockspaceBlockDetailRead | Error | Resolving | None:
    """Get a block's attribution

     One block from the books: its bytes, the protocols and the top tokens that claimed them. Analytics
    come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetBlockspaceBlockChain):
        network (Network): A Bitcoin network.
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BlockspaceBlockDetailRead | Error | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            height=height,
            client=client,
        )
    ).parsed
