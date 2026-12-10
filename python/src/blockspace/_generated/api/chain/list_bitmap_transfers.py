from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bitmap_transfer_page import BitmapTransferPage
from ...models.error import Error
from ...models.list_bitmap_transfers_chain import (
    ListBitmapTransfersChain,
)
from ...models.list_bitmap_transfers_order import (
    ListBitmapTransfersOrder,
)
from ...models.network import Network
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListBitmapTransfersChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    bitmap_number: int | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBitmapTransfersOrder | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["bitmap_number"] = bitmap_number

    params["address"] = address

    params["txid"] = txid

    params["from_height"] = from_height

    params["to_height"] = to_height

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/bitmap/transfers".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BitmapTransferPage | Error | None:
    if response.status_code == 200:
        response_200 = BitmapTransferPage.from_dict(response.json())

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
) -> Response[BitmapTransferPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListBitmapTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    bitmap_number: int | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBitmapTransfersOrder | Unset = "desc",
) -> Response[BitmapTransferPage | Error]:
    """List bitmap transfers

     Bitmap ownership changes, newest first by default.

    Args:
        chain (ListBitmapTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        bitmap_number (int | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBitmapTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitmapTransferPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        bitmap_number=bitmap_number,
        address=address,
        txid=txid,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListBitmapTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    bitmap_number: int | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBitmapTransfersOrder | Unset = "desc",
) -> BitmapTransferPage | Error | None:
    """List bitmap transfers

     Bitmap ownership changes, newest first by default.

    Args:
        chain (ListBitmapTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        bitmap_number (int | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBitmapTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitmapTransferPage | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        cursor=cursor,
        bitmap_number=bitmap_number,
        address=address,
        txid=txid,
        from_height=from_height,
        to_height=to_height,
        order=order,
    ).parsed


async def asyncio_detailed(
    chain: ListBitmapTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    bitmap_number: int | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBitmapTransfersOrder | Unset = "desc",
) -> Response[BitmapTransferPage | Error]:
    """List bitmap transfers

     Bitmap ownership changes, newest first by default.

    Args:
        chain (ListBitmapTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        bitmap_number (int | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBitmapTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BitmapTransferPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        bitmap_number=bitmap_number,
        address=address,
        txid=txid,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListBitmapTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    bitmap_number: int | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBitmapTransfersOrder | Unset = "desc",
) -> BitmapTransferPage | Error | None:
    """List bitmap transfers

     Bitmap ownership changes, newest first by default.

    Args:
        chain (ListBitmapTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        bitmap_number (int | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBitmapTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BitmapTransferPage | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            cursor=cursor,
            bitmap_number=bitmap_number,
            address=address,
            txid=txid,
            from_height=from_height,
            to_height=to_height,
            order=order,
        )
    ).parsed
