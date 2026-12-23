from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_asset_transfers_chain import (
    ListAssetTransfersChain,
)
from ...models.list_asset_transfers_order import (
    ListAssetTransfersOrder,
)
from ...models.network import Network
from ...models.transfer_page import TransferPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListAssetTransfersChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListAssetTransfersOrder | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["from_height"] = from_height

    params["to_height"] = to_height

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/assets/{protocol}/{asset_id}/transfers".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            protocol=quote(str(protocol), safe=""),
            asset_id=quote(str(asset_id), safe=""),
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
    chain: ListAssetTransfersChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListAssetTransfersOrder | Unset = "desc",
) -> Response[Error | TransferPage]:
    """List an asset's transfers

     Movements of one asset, newest first by default. Coverage. Transfers are materialized per source
    from when its refresh started; on btc mainnet, inscription transfers cover a rolling window of the
    last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their refresh
    began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListAssetTransfersChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListAssetTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TransferPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
        limit=limit,
        cursor=cursor,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListAssetTransfersChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListAssetTransfersOrder | Unset = "desc",
) -> Error | TransferPage | None:
    """List an asset's transfers

     Movements of one asset, newest first by default. Coverage. Transfers are materialized per source
    from when its refresh started; on btc mainnet, inscription transfers cover a rolling window of the
    last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their refresh
    began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListAssetTransfersChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListAssetTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TransferPage
    """

    return sync_detailed(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
        client=client,
        limit=limit,
        cursor=cursor,
        from_height=from_height,
        to_height=to_height,
        order=order,
    ).parsed


async def asyncio_detailed(
    chain: ListAssetTransfersChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListAssetTransfersOrder | Unset = "desc",
) -> Response[Error | TransferPage]:
    """List an asset's transfers

     Movements of one asset, newest first by default. Coverage. Transfers are materialized per source
    from when its refresh started; on btc mainnet, inscription transfers cover a rolling window of the
    last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their refresh
    began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListAssetTransfersChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListAssetTransfersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TransferPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
        limit=limit,
        cursor=cursor,
        from_height=from_height,
        to_height=to_height,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListAssetTransfersChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
    order: ListAssetTransfersOrder | Unset = "desc",
) -> Error | TransferPage | None:
    """List an asset's transfers

     Movements of one asset, newest first by default. Coverage. Transfers are materialized per source
    from when its refresh started; on btc mainnet, inscription transfers cover a rolling window of the
    last 30 days (about 4,320 blocks), and BRC-20 and rune transfers start at the height their refresh
    began (no earlier history yet). `GET …/chain/sources` shows each source's indexed height.

    Args:
        chain (ListAssetTransfersChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):
        order (ListAssetTransfersOrder | Unset):  Default: 'desc'.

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
            protocol=protocol,
            asset_id=asset_id,
            client=client,
            limit=limit,
            cursor=cursor,
            from_height=from_height,
            to_height=to_height,
            order=order,
        )
    ).parsed
