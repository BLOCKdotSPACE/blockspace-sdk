from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.holder_coverage_page import HolderCoveragePage
from ...models.list_address_ranking_coverage_book import (
    ListAddressRankingCoverageBook,
)
from ...models.list_address_ranking_coverage_chain import (
    ListAddressRankingCoverageChain,
)
from ...models.list_address_ranking_coverage_denom import (
    ListAddressRankingCoverageDenom,
)
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListAddressRankingCoverageChain,
    network: Network,
    *,
    book: ListAddressRankingCoverageBook | Unset = "a",
    denom: ListAddressRankingCoverageDenom | Unset = "bytes",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_book: str | Unset = UNSET
    if not isinstance(book, Unset):
        json_book = book

    params["book"] = json_book

    json_denom: str | Unset = UNSET
    if not isinstance(denom, Unset):
        json_denom = denom

    params["denom"] = json_denom

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/rankings/addresses/coverage".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | HolderCoveragePage | Resolving | None:
    if response.status_code == 200:
        response_200 = HolderCoveragePage.from_dict(response.json())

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
) -> Response[Error | HolderCoveragePage | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListAddressRankingCoverageChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    book: ListAddressRankingCoverageBook | Unset = "a",
    denom: ListAddressRankingCoverageDenom | Unset = "bytes",
) -> Response[Error | HolderCoveragePage | Resolving]:
    """Address ranking coverage

     How much of each protocol's bytes the holders index places on addresses. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListAddressRankingCoverageChain):
        network (Network): A Bitcoin network.
        book (ListAddressRankingCoverageBook | Unset):  Default: 'a'.
        denom (ListAddressRankingCoverageDenom | Unset):  Default: 'bytes'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HolderCoveragePage | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        book=book,
        denom=denom,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListAddressRankingCoverageChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    book: ListAddressRankingCoverageBook | Unset = "a",
    denom: ListAddressRankingCoverageDenom | Unset = "bytes",
) -> Error | HolderCoveragePage | Resolving | None:
    """Address ranking coverage

     How much of each protocol's bytes the holders index places on addresses. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListAddressRankingCoverageChain):
        network (Network): A Bitcoin network.
        book (ListAddressRankingCoverageBook | Unset):  Default: 'a'.
        denom (ListAddressRankingCoverageDenom | Unset):  Default: 'bytes'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HolderCoveragePage | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        book=book,
        denom=denom,
    ).parsed


async def asyncio_detailed(
    chain: ListAddressRankingCoverageChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    book: ListAddressRankingCoverageBook | Unset = "a",
    denom: ListAddressRankingCoverageDenom | Unset = "bytes",
) -> Response[Error | HolderCoveragePage | Resolving]:
    """Address ranking coverage

     How much of each protocol's bytes the holders index places on addresses. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListAddressRankingCoverageChain):
        network (Network): A Bitcoin network.
        book (ListAddressRankingCoverageBook | Unset):  Default: 'a'.
        denom (ListAddressRankingCoverageDenom | Unset):  Default: 'bytes'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | HolderCoveragePage | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        book=book,
        denom=denom,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListAddressRankingCoverageChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    book: ListAddressRankingCoverageBook | Unset = "a",
    denom: ListAddressRankingCoverageDenom | Unset = "bytes",
) -> Error | HolderCoveragePage | Resolving | None:
    """Address ranking coverage

     How much of each protocol's bytes the holders index places on addresses. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListAddressRankingCoverageChain):
        network (Network): A Bitcoin network.
        book (ListAddressRankingCoverageBook | Unset):  Default: 'a'.
        denom (ListAddressRankingCoverageDenom | Unset):  Default: 'bytes'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | HolderCoveragePage | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            book=book,
            denom=denom,
        )
    ).parsed
