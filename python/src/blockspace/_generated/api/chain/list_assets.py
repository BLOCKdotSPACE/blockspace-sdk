from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_page import AssetPage
from ...models.error import Error
from ...models.list_assets_chain import ListAssetsChain
from ...models.network import Network
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListAssetsChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    protocol: str | Unset = UNSET,
    source: str | Unset = UNSET,
    name: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["protocol"] = protocol

    params["source"] = source

    params["name"] = name

    params["symbol"] = symbol

    params["from_height"] = from_height

    params["to_height"] = to_height

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/assets".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AssetPage | Error | None:
    if response.status_code == 200:
        response_200 = AssetPage.from_dict(response.json())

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
) -> Response[AssetPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListAssetsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    protocol: str | Unset = UNSET,
    source: str | Unset = UNSET,
    name: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Response[AssetPage | Error]:
    """List assets

     Every indexed asset (runes, inscriptions, bitmaps, BRC-20 ticks and the other protocols' tokens).
    Filter by protocol, source, name or symbol.

    Args:
        chain (ListAssetsChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        protocol (str | Unset):
        source (str | Unset):
        name (str | Unset):
        symbol (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        protocol=protocol,
        source=source,
        name=name,
        symbol=symbol,
        from_height=from_height,
        to_height=to_height,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListAssetsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    protocol: str | Unset = UNSET,
    source: str | Unset = UNSET,
    name: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> AssetPage | Error | None:
    """List assets

     Every indexed asset (runes, inscriptions, bitmaps, BRC-20 ticks and the other protocols' tokens).
    Filter by protocol, source, name or symbol.

    Args:
        chain (ListAssetsChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        protocol (str | Unset):
        source (str | Unset):
        name (str | Unset):
        symbol (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetPage | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        offset=offset,
        protocol=protocol,
        source=source,
        name=name,
        symbol=symbol,
        from_height=from_height,
        to_height=to_height,
    ).parsed


async def asyncio_detailed(
    chain: ListAssetsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    protocol: str | Unset = UNSET,
    source: str | Unset = UNSET,
    name: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Response[AssetPage | Error]:
    """List assets

     Every indexed asset (runes, inscriptions, bitmaps, BRC-20 ticks and the other protocols' tokens).
    Filter by protocol, source, name or symbol.

    Args:
        chain (ListAssetsChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        protocol (str | Unset):
        source (str | Unset):
        name (str | Unset):
        symbol (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssetPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        protocol=protocol,
        source=source,
        name=name,
        symbol=symbol,
        from_height=from_height,
        to_height=to_height,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListAssetsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    protocol: str | Unset = UNSET,
    source: str | Unset = UNSET,
    name: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> AssetPage | Error | None:
    """List assets

     Every indexed asset (runes, inscriptions, bitmaps, BRC-20 ticks and the other protocols' tokens).
    Filter by protocol, source, name or symbol.

    Args:
        chain (ListAssetsChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        protocol (str | Unset):
        source (str | Unset):
        name (str | Unset):
        symbol (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssetPage | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            offset=offset,
            protocol=protocol,
            source=source,
            name=name,
            symbol=symbol,
            from_height=from_height,
            to_height=to_height,
        )
    ).parsed
