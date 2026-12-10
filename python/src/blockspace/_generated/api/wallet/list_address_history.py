from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.address_tx_page import AddressTxPage
from ...models.error import Error
from ...models.list_address_history_chain import (
    ListAddressHistoryChain,
)
from ...models.network import Network
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListAddressHistoryChain,
    network: Network,
    address: str,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/wallet/addresses/{address}/history".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            address=quote(str(address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AddressTxPage | Error | None:
    if response.status_code == 200:
        response_200 = AddressTxPage.from_dict(response.json())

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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())

        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AddressTxPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListAddressHistoryChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[AddressTxPage | Error]:
    """List an address's transactions

     Every transaction touching one address, oldest first, unconfirmed last. On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (ListAddressHistoryChain):
        network (Network): A Bitcoin network.
        address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressTxPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        address=address,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListAddressHistoryChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> AddressTxPage | Error | None:
    """List an address's transactions

     Every transaction touching one address, oldest first, unconfirmed last. On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (ListAddressHistoryChain):
        network (Network): A Bitcoin network.
        address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressTxPage | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        address=address,
        client=client,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    chain: ListAddressHistoryChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[AddressTxPage | Error]:
    """List an address's transactions

     Every transaction touching one address, oldest first, unconfirmed last. On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (ListAddressHistoryChain):
        network (Network): A Bitcoin network.
        address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddressTxPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        address=address,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListAddressHistoryChain,
    network: Network,
    address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> AddressTxPage | Error | None:
    """List an address's transactions

     Every transaction touching one address, oldest first, unconfirmed last. On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (ListAddressHistoryChain):
        network (Network): A Bitcoin network.
        address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddressTxPage | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            address=address,
            client=client,
            limit=limit,
            offset=offset,
        )
    ).parsed
