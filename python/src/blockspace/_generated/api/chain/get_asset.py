from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_read import AssetRead
from ...models.error import Error
from ...models.get_asset_chain import GetAssetChain
from ...models.network import Network
from ...types import Response


def _get_kwargs(
    chain: GetAssetChain,
    network: Network,
    protocol: str,
    asset_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/assets/{protocol}/{asset_id}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            protocol=quote(str(protocol), safe=""),
            asset_id=quote(str(asset_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AssetRead | Error | None:
    if response.status_code == 200:
        response_200 = AssetRead.from_dict(response.json())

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
) -> Response[AssetRead | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetAssetChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AssetRead | Error]:
    """Get an asset

     One asset by protocol and id.

    Args:
        chain (GetAssetChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetRead | Error]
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
    chain: GetAssetChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> AssetRead | Error | None:
    """Get an asset

     One asset by protocol and id.

    Args:
        chain (GetAssetChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetRead | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        protocol=protocol,
        asset_id=asset_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetAssetChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AssetRead | Error]:
    """Get an asset

     One asset by protocol and id.

    Args:
        chain (GetAssetChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetRead | Error]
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
    chain: GetAssetChain,
    network: Network,
    protocol: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> AssetRead | Error | None:
    """Get an asset

     One asset by protocol and id.

    Args:
        chain (GetAssetChain):
        network (Network): A Bitcoin network.
        protocol (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetRead | Error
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
