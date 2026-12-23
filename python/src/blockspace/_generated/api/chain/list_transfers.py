from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_transfers_chain import (
    ListTransfersChain,
)
from ...models.list_transfers_order import (
    ListTransfersOrder,
)
from ...models.network import Network
from ...models.transfer_page import TransferPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListTransfersChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    protocol: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    address: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListTransfersOrder | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["protocol"] = protocol

    params["asset_id"] = asset_id

    params["txid"] = txid

    params["address"] = address

    params["operation"] = operation

    params["from_height"] = from_height

    params["to_height"] = to_height

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/transfers".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TransferPage | None:
    if response.status_code == 200:
        response_200 = TransferPage.from_dict(response.json())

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
) -> Response[Error | TransferPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    protocol: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    address: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListTransfersOrder | Unset = "desc",
) -> Response[Error | TransferPage]:
    """List transfers

     Asset movements (mints, transfers, burns) across protocols, newest first by default. Filter by
    protocol, asset, transaction, address or height range. Coverage. Transfers are materialized per
    source from when its refresh started; on btc mainnet, inscription transfers cover a rolling window
    of the last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their
    refresh began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        protocol (str | Unset):
        asset_id (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        address (str | Unset):
        operation (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TransferPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        protocol=protocol,
        asset_id=asset_id,
        txid=txid,
        address=address,
        operation=operation,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    protocol: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    address: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListTransfersOrder | Unset = "desc",
) -> Error | TransferPage | None:
    """List transfers

     Asset movements (mints, transfers, burns) across protocols, newest first by default. Filter by
    protocol, asset, transaction, address or height range. Coverage. Transfers are materialized per
    source from when its refresh started; on btc mainnet, inscription transfers cover a rolling window
    of the last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their
    refresh began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        protocol (str | Unset):
        asset_id (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        address (str | Unset):
        operation (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TransferPage
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        cursor=cursor,
        protocol=protocol,
        asset_id=asset_id,
        txid=txid,
        address=address,
        operation=operation,
        from_height=from_height,
        to_height=to_height,
        order=order,
    ).parsed


async def asyncio_detailed(
    chain: ListTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    protocol: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    address: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListTransfersOrder | Unset = "desc",
) -> Response[Error | TransferPage]:
    """List transfers

     Asset movements (mints, transfers, burns) across protocols, newest first by default. Filter by
    protocol, asset, transaction, address or height range. Coverage. Transfers are materialized per
    source from when its refresh started; on btc mainnet, inscription transfers cover a rolling window
    of the last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their
    refresh began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        protocol (str | Unset):
        asset_id (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        address (str | Unset):
        operation (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TransferPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        protocol=protocol,
        asset_id=asset_id,
        txid=txid,
        address=address,
        operation=operation,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListTransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    protocol: str | Unset = UNSET,
    asset_id: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    address: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListTransfersOrder | Unset = "desc",
) -> Error | TransferPage | None:
    """List transfers

     Asset movements (mints, transfers, burns) across protocols, newest first by default. Filter by
    protocol, asset, transaction, address or height range. Coverage. Transfers are materialized per
    source from when its refresh started; on btc mainnet, inscription transfers cover a rolling window
    of the last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their
    refresh began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListTransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        protocol (str | Unset):
        asset_id (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        address (str | Unset):
        operation (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TransferPage
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            cursor=cursor,
            protocol=protocol,
            asset_id=asset_id,
            txid=txid,
            address=address,
            operation=operation,
            from_height=from_height,
            to_height=to_height,
            order=order,
        )
    ).parsed
