from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_asset_supply_chain import (
    GetAssetSupplyChain,
)
from ...models.network import Network
from ...models.supply_read import SupplyRead
from ...types import Response


def _get_kwargs(
    chain: GetAssetSupplyChain,
    network: Network,
    protocol: str,
    asset_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/assets/{protocol}/{asset_id}/supply".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            protocol=quote(str(protocol), safe=""),
            asset_id=quote(str(asset_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SupplyRead | None:
    if response.status_code == 200:
        response_200 = SupplyRead.from_dict(response.json())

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
) -> Response[Error | SupplyRead]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetAssetSupplyChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SupplyRead]:
    """Get an asset's supply

     Minted, burned and circulating supply of one asset, in base units.

    Args:
        chain (GetAssetSupplyChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplyRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetAssetSupplyChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SupplyRead | None:
    """Get an asset's supply

     Minted, burned and circulating supply of one asset, in base units.

    Args:
        chain (GetAssetSupplyChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplyRead
    """

    return sync_detailed(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetAssetSupplyChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SupplyRead]:
    """Get an asset's supply

     Minted, burned and circulating supply of one asset, in base units.

    Args:
        chain (GetAssetSupplyChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SupplyRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetAssetSupplyChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SupplyRead | None:
    """Get an asset's supply

     Minted, burned and circulating supply of one asset, in base units.

    Args:
        chain (GetAssetSupplyChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SupplyRead
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            protocol=protocol,
            asset_id=asset_id,
            client=client,
        )
    ).parsed
