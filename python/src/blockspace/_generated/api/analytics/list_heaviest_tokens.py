from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_heaviest_tokens_book import (
    ListHeaviestTokensBook,
)
from ...models.list_heaviest_tokens_chain import (
    ListHeaviestTokensChain,
)
from ...models.list_heaviest_tokens_denom import (
    ListHeaviestTokensDenom,
)
from ...models.network import Network
from ...models.ranked_token_page import RankedTokenPage
from ...models.resolving import Resolving
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListHeaviestTokensChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListHeaviestTokensBook | Unset = "a",
    denom: ListHeaviestTokensDenom | Unset = "bytes",
    family: str | Unset = UNSET,
    sub: str | Unset = UNSET,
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

    params["family"] = family

    params["sub"] = sub

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/rankings/heaviest".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RankedTokenPage | Resolving | None:
    if response.status_code == 200:
        response_200 = RankedTokenPage.from_dict(response.json())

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
) -> Response[Error | RankedTokenPage | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListHeaviestTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListHeaviestTokensBook | Unset = "a",
    denom: ListHeaviestTokensDenom | Unset = "bytes",
    family: str | Unset = UNSET,
    sub: str | Unset = UNSET,
) -> Response[Error | RankedTokenPage | Resolving]:
    """Heaviest tokens

     Every kind of token ranked by everything its operations bought (book A by default); narrow with
    `family` and `sub`. Analytics come from the Blockspace books (BTI); figures are bounded by the
    books' frontier, which `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (ListHeaviestTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListHeaviestTokensBook | Unset):  Default: 'a'.
        denom (ListHeaviestTokensDenom | Unset):  Default: 'bytes'.
        family (str | Unset):
        sub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RankedTokenPage | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        book=book,
        denom=denom,
        family=family,
        sub=sub,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListHeaviestTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListHeaviestTokensBook | Unset = "a",
    denom: ListHeaviestTokensDenom | Unset = "bytes",
    family: str | Unset = UNSET,
    sub: str | Unset = UNSET,
) -> Error | RankedTokenPage | Resolving | None:
    """Heaviest tokens

     Every kind of token ranked by everything its operations bought (book A by default); narrow with
    `family` and `sub`. Analytics come from the Blockspace books (BTI); figures are bounded by the
    books' frontier, which `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (ListHeaviestTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListHeaviestTokensBook | Unset):  Default: 'a'.
        denom (ListHeaviestTokensDenom | Unset):  Default: 'bytes'.
        family (str | Unset):
        sub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RankedTokenPage | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        offset=offset,
        book=book,
        denom=denom,
        family=family,
        sub=sub,
    ).parsed


async def asyncio_detailed(
    chain: ListHeaviestTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListHeaviestTokensBook | Unset = "a",
    denom: ListHeaviestTokensDenom | Unset = "bytes",
    family: str | Unset = UNSET,
    sub: str | Unset = UNSET,
) -> Response[Error | RankedTokenPage | Resolving]:
    """Heaviest tokens

     Every kind of token ranked by everything its operations bought (book A by default); narrow with
    `family` and `sub`. Analytics come from the Blockspace books (BTI); figures are bounded by the
    books' frontier, which `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (ListHeaviestTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListHeaviestTokensBook | Unset):  Default: 'a'.
        denom (ListHeaviestTokensDenom | Unset):  Default: 'bytes'.
        family (str | Unset):
        sub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RankedTokenPage | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        book=book,
        denom=denom,
        family=family,
        sub=sub,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListHeaviestTokensChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    book: ListHeaviestTokensBook | Unset = "a",
    denom: ListHeaviestTokensDenom | Unset = "bytes",
    family: str | Unset = UNSET,
    sub: str | Unset = UNSET,
) -> Error | RankedTokenPage | Resolving | None:
    """Heaviest tokens

     Every kind of token ranked by everything its operations bought (book A by default); narrow with
    `family` and `sub`. Analytics come from the Blockspace books (BTI); figures are bounded by the
    books' frontier, which `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (ListHeaviestTokensChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        book (ListHeaviestTokensBook | Unset):  Default: 'a'.
        denom (ListHeaviestTokensDenom | Unset):  Default: 'bytes'.
        family (str | Unset):
        sub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RankedTokenPage | Resolving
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
            family=family,
            sub=sub,
        )
    ).parsed
