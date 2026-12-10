from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.census_transaction_read import CensusTransactionRead
from ...models.error import Error
from ...models.get_census_transaction_chain import (
    GetCensusTransactionChain,
)
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import Response


def _get_kwargs(
    chain: GetCensusTransactionChain,
    network: Network,
    height: int,
    tx_index: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/census/transactions/{height}/{tx_index}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            height=quote(str(height), safe=""),
            tx_index=quote(str(tx_index), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CensusTransactionRead | Error | Resolving | None:
    if response.status_code == 200:
        response_200 = CensusTransactionRead.from_dict(response.json())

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
) -> Response[CensusTransactionRead | Error | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetCensusTransactionChain,
    network: Network,
    height: int,
    tx_index: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CensusTransactionRead | Error | Resolving]:
    """Get a census transaction

     One transaction as the census counted it. Analytics come from the Blockspace books (BTI); figures
    are bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null,
    never 0.

    Args:
        chain (GetCensusTransactionChain):
        network (Network): A Bitcoin network.
        height (int):
        tx_index (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CensusTransactionRead | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        height=height,
        tx_index=tx_index,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetCensusTransactionChain,
    network: Network,
    height: int,
    tx_index: int,
    *,
    client: AuthenticatedClient | Client,
) -> CensusTransactionRead | Error | Resolving | None:
    """Get a census transaction

     One transaction as the census counted it. Analytics come from the Blockspace books (BTI); figures
    are bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null,
    never 0.

    Args:
        chain (GetCensusTransactionChain):
        network (Network): A Bitcoin network.
        height (int):
        tx_index (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CensusTransactionRead | Error | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        height=height,
        tx_index=tx_index,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetCensusTransactionChain,
    network: Network,
    height: int,
    tx_index: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CensusTransactionRead | Error | Resolving]:
    """Get a census transaction

     One transaction as the census counted it. Analytics come from the Blockspace books (BTI); figures
    are bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null,
    never 0.

    Args:
        chain (GetCensusTransactionChain):
        network (Network): A Bitcoin network.
        height (int):
        tx_index (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CensusTransactionRead | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        height=height,
        tx_index=tx_index,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetCensusTransactionChain,
    network: Network,
    height: int,
    tx_index: int,
    *,
    client: AuthenticatedClient | Client,
) -> CensusTransactionRead | Error | Resolving | None:
    """Get a census transaction

     One transaction as the census counted it. Analytics come from the Blockspace books (BTI); figures
    are bounded by the books' frontier, which `as_of_height` reports. A figure not measured is null,
    never 0.

    Args:
        chain (GetCensusTransactionChain):
        network (Network): A Bitcoin network.
        height (int):
        tx_index (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CensusTransactionRead | Error | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            height=height,
            tx_index=tx_index,
            client=client,
        )
    ).parsed
