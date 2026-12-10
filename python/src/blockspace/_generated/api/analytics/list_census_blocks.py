from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.census_block_page import CensusBlockPage
from ...models.error import Error
from ...models.list_census_blocks_chain import (
    ListCensusBlocksChain,
)
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListCensusBlocksChain,
    network: Network,
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["to_height"] = to_height

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/census/blocks".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CensusBlockPage | Error | Resolving | None:
    if response.status_code == 200:
        response_200 = CensusBlockPage.from_dict(response.json())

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
) -> Response[CensusBlockPage | Error | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListCensusBlocksChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Response[CensusBlockPage | Error | Resolving]:
    """List census blocks

     The census's blocks, newest first. Analytics come from the Blockspace books (BTI); figures are
    bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null, never
    0.

    Args:
        chain (ListCensusBlocksChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CensusBlockPage | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        to_height=to_height,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListCensusBlocksChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> CensusBlockPage | Error | Resolving | None:
    """List census blocks

     The census's blocks, newest first. Analytics come from the Blockspace books (BTI); figures are
    bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null, never
    0.

    Args:
        chain (ListCensusBlocksChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CensusBlockPage | Error | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        cursor=cursor,
        to_height=to_height,
    ).parsed


async def asyncio_detailed(
    chain: ListCensusBlocksChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Response[CensusBlockPage | Error | Resolving]:
    """List census blocks

     The census's blocks, newest first. Analytics come from the Blockspace books (BTI); figures are
    bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null, never
    0.

    Args:
        chain (ListCensusBlocksChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CensusBlockPage | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        to_height=to_height,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListCensusBlocksChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> CensusBlockPage | Error | Resolving | None:
    """List census blocks

     The census's blocks, newest first. Analytics come from the Blockspace books (BTI); figures are
    bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null, never
    0.

    Args:
        chain (ListCensusBlocksChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CensusBlockPage | Error | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            cursor=cursor,
            to_height=to_height,
        )
    ).parsed
