from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_tokens_book import ListTokensBook
from ...models.list_tokens_chain import ListTokensChain
from ...models.list_tokens_denom import ListTokensDenom
from ...models.list_tokens_sort import ListTokensSort
from ...models.network import Network
from ...models.resolving import Resolving
from ...models.token_page import TokenPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListTokensChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListTokensBook | Unset = "a",
    denom: ListTokensDenom | Unset = "bytes",
    sort: ListTokensSort | Unset = "attributed",
    protocol: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    json_book: str | Unset = UNSET
    if not isinstance(book, Unset):
        json_book = book

    params["book"] = json_book

    json_denom: str | Unset = UNSET
    if not isinstance(denom, Unset):
        json_denom = denom

    params["denom"] = json_denom

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["protocol"] = protocol

    params["q"] = q

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/tokens".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Resolving | TokenPage | None:
    if response.status_code == 200:
        response_200 = TokenPage.from_dict(response.json())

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
) -> Response[Error | Resolving | TokenPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListTokensBook | Unset = "a",
    denom: ListTokensDenom | Unset = "bytes",
    sort: ListTokensSort | Unset = "attributed",
    protocol: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Response[Error | Resolving | TokenPage]:
    """List tokens

     The token table: per token, its books, operations, fees and supply. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListTokensBook | Unset):  Default: 'a'.
        denom (ListTokensDenom | Unset):  Default: 'bytes'.
        sort (ListTokensSort | Unset):  Default: 'attributed'.
        protocol (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Resolving | TokenPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        book=book,
        denom=denom,
        sort=sort,
        protocol=protocol,
        q=q,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListTokensBook | Unset = "a",
    denom: ListTokensDenom | Unset = "bytes",
    sort: ListTokensSort | Unset = "attributed",
    protocol: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Error | Resolving | TokenPage | None:
    """List tokens

     The token table: per token, its books, operations, fees and supply. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListTokensBook | Unset):  Default: 'a'.
        denom (ListTokensDenom | Unset):  Default: 'bytes'.
        sort (ListTokensSort | Unset):  Default: 'attributed'.
        protocol (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Resolving | TokenPage
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        offset=offset,
        book=book,
        denom=denom,
        sort=sort,
        protocol=protocol,
        q=q,
    ).parsed


async def asyncio_detailed(
    chain: ListTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListTokensBook | Unset = "a",
    denom: ListTokensDenom | Unset = "bytes",
    sort: ListTokensSort | Unset = "attributed",
    protocol: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Response[Error | Resolving | TokenPage]:
    """List tokens

     The token table: per token, its books, operations, fees and supply. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListTokensBook | Unset):  Default: 'a'.
        denom (ListTokensDenom | Unset):  Default: 'bytes'.
        sort (ListTokensSort | Unset):  Default: 'attributed'.
        protocol (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Resolving | TokenPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        book=book,
        denom=denom,
        sort=sort,
        protocol=protocol,
        q=q,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListTokensBook | Unset = "a",
    denom: ListTokensDenom | Unset = "bytes",
    sort: ListTokensSort | Unset = "attributed",
    protocol: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Error | Resolving | TokenPage | None:
    """List tokens

     The token table: per token, its books, operations, fees and supply. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListTokensBook | Unset):  Default: 'a'.
        denom (ListTokensDenom | Unset):  Default: 'bytes'.
        sort (ListTokensSort | Unset):  Default: 'attributed'.
        protocol (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Resolving | TokenPage
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            offset=offset,
            book=book,
            denom=denom,
            sort=sort,
            protocol=protocol,
            q=q,
        )
    ).parsed
