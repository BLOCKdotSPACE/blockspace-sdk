from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.brc_20_transfer_page import Brc20TransferPage
from ...models.error import Error
from ...models.list_brc_20_transfers_chain import (
    ListBrc20TransfersChain,
)
from ...models.list_brc_20_transfers_operation import (
    ListBrc20TransfersOperation,
)
from ...models.list_brc_20_transfers_order import (
    ListBrc20TransfersOrder,
)
from ...models.network import Network
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListBrc20TransfersChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    tick: str | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    inscription_id: str | Unset = UNSET,
    operation: ListBrc20TransfersOperation | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBrc20TransfersOrder | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["tick"] = tick

    params["address"] = address

    params["txid"] = txid

    params["inscription_id"] = inscription_id

    json_operation: str | Unset = UNSET
    if not isinstance(operation, Unset):
        json_operation = operation

    params["operation"] = json_operation

    params["from_height"] = from_height

    params["to_height"] = to_height

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/brc20/transfers".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Brc20TransferPage | Error | None:
    if response.status_code == 200:
        response_200 = Brc20TransferPage.from_dict(response.json())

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
) -> Response[Brc20TransferPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListBrc20TransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    tick: str | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    inscription_id: str | Unset = UNSET,
    operation: ListBrc20TransfersOperation | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBrc20TransfersOrder | Unset = "desc",
) -> Response[Brc20TransferPage | Error]:
    """List BRC-20 events

     Deploy, mint and transfer events, newest first by default.

    Args:
        chain (ListBrc20TransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        tick (str | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        inscription_id (str | Unset):
        operation (ListBrc20TransfersOperation | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBrc20TransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Brc20TransferPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        tick=tick,
        address=address,
        txid=txid,
        inscription_id=inscription_id,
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
    chain: ListBrc20TransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    tick: str | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    inscription_id: str | Unset = UNSET,
    operation: ListBrc20TransfersOperation | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBrc20TransfersOrder | Unset = "desc",
) -> Brc20TransferPage | Error | None:
    """List BRC-20 events

     Deploy, mint and transfer events, newest first by default.

    Args:
        chain (ListBrc20TransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        tick (str | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        inscription_id (str | Unset):
        operation (ListBrc20TransfersOperation | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBrc20TransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Brc20TransferPage | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        cursor=cursor,
        tick=tick,
        address=address,
        txid=txid,
        inscription_id=inscription_id,
        operation=operation,
        from_height=from_height,
        to_height=to_height,
        order=order,
    ).parsed


async def asyncio_detailed(
    chain: ListBrc20TransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    tick: str | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    inscription_id: str | Unset = UNSET,
    operation: ListBrc20TransfersOperation | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBrc20TransfersOrder | Unset = "desc",
) -> Response[Brc20TransferPage | Error]:
    """List BRC-20 events

     Deploy, mint and transfer events, newest first by default.

    Args:
        chain (ListBrc20TransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        tick (str | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        inscription_id (str | Unset):
        operation (ListBrc20TransfersOperation | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBrc20TransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Brc20TransferPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        cursor=cursor,
        tick=tick,
        address=address,
        txid=txid,
        inscription_id=inscription_id,
        operation=operation,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListBrc20TransfersChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    tick: str | Unset = UNSET,
    address: str | Unset = UNSET,
    txid: str | Unset = UNSET,
    inscription_id: str | Unset = UNSET,
    operation: ListBrc20TransfersOperation | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListBrc20TransfersOrder | Unset = "desc",
) -> Brc20TransferPage | Error | None:
    """List BRC-20 events

     Deploy, mint and transfer events, newest first by default.

    Args:
        chain (ListBrc20TransfersChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        tick (str | Unset):
        address (str | Unset):
        txid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        inscription_id (str | Unset):
        operation (ListBrc20TransfersOperation | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListBrc20TransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Brc20TransferPage | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            cursor=cursor,
            tick=tick,
            address=address,
            txid=txid,
            inscription_id=inscription_id,
            operation=operation,
            from_height=from_height,
            to_height=to_height,
            order=order,
        )
    ).parsed
