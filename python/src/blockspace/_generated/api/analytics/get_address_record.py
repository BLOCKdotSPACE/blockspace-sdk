from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_record_read import AddressRecordRead
from ...models.error import Error
from ...models.get_address_record_book import (
    GetAddressRecordBook,
)
from ...models.get_address_record_chain import (
    GetAddressRecordChain,
)
from ...models.get_address_record_denom import (
    GetAddressRecordDenom,
)
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: GetAddressRecordChain,
    network: Network,
    address: str,
    *,
    book: GetAddressRecordBook | Unset = "a",
    denom: GetAddressRecordDenom | Unset = "bytes",
    limit: int | Unset = 100,
    offset: int | Unset = 0,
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

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/addresses/{address}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AddressRecordRead | Error | Resolving | None:
    if response.status_code == 200:
        response_200 = AddressRecordRead.from_dict(response.json())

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
) -> Response[AddressRecordRead | Error | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetAddressRecordChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    book: GetAddressRecordBook | Unset = "a",
    denom: GetAddressRecordDenom | Unset = "bytes",
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[AddressRecordRead | Error | Resolving]:
    """Get an address's record

     One address (or a non-standard script's hex): its holdings and what backs them. Analytics come from
    the Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height`
    reports. A figure not measured is null, never 0.

    Args:
        chain (GetAddressRecordChain):
        network (Network): A Bitcoin network.
        address (str):
        book (GetAddressRecordBook | Unset):  Default: 'a'.
        denom (GetAddressRecordDenom | Unset):  Default: 'bytes'.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressRecordRead | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        address=address,
        book=book,
        denom=denom,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetAddressRecordChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    book: GetAddressRecordBook | Unset = "a",
    denom: GetAddressRecordDenom | Unset = "bytes",
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> AddressRecordRead | Error | Resolving | None:
    """Get an address's record

     One address (or a non-standard script's hex): its holdings and what backs them. Analytics come from
    the Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height`
    reports. A figure not measured is null, never 0.

    Args:
        chain (GetAddressRecordChain):
        network (Network): A Bitcoin network.
        address (str):
        book (GetAddressRecordBook | Unset):  Default: 'a'.
        denom (GetAddressRecordDenom | Unset):  Default: 'bytes'.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressRecordRead | Error | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        address=address,
        client=client,
        book=book,
        denom=denom,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    chain: GetAddressRecordChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    book: GetAddressRecordBook | Unset = "a",
    denom: GetAddressRecordDenom | Unset = "bytes",
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[AddressRecordRead | Error | Resolving]:
    """Get an address's record

     One address (or a non-standard script's hex): its holdings and what backs them. Analytics come from
    the Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height`
    reports. A figure not measured is null, never 0.

    Args:
        chain (GetAddressRecordChain):
        network (Network): A Bitcoin network.
        address (str):
        book (GetAddressRecordBook | Unset):  Default: 'a'.
        denom (GetAddressRecordDenom | Unset):  Default: 'bytes'.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressRecordRead | Error | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        address=address,
        book=book,
        denom=denom,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetAddressRecordChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    book: GetAddressRecordBook | Unset = "a",
    denom: GetAddressRecordDenom | Unset = "bytes",
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> AddressRecordRead | Error | Resolving | None:
    """Get an address's record

     One address (or a non-standard script's hex): its holdings and what backs them. Analytics come from
    the Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height`
    reports. A figure not measured is null, never 0.

    Args:
        chain (GetAddressRecordChain):
        network (Network): A Bitcoin network.
        address (str):
        book (GetAddressRecordBook | Unset):  Default: 'a'.
        denom (GetAddressRecordDenom | Unset):  Default: 'bytes'.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressRecordRead | Error | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            address=address,
            client=client,
            book=book,
            denom=denom,
            limit=limit,
            offset=offset,
        )
    ).parsed
