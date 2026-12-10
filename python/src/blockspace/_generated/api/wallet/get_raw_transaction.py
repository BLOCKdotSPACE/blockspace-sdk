from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_raw_transaction_chain import (
    GetRawTransactionChain,
)
from ...models.network import Network
from ...models.raw_transaction_read import RawTransactionRead
from ...types import Response


def _get_kwargs(
    chain: GetRawTransactionChain,
    network: Network,
    txid: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/wallet/transactions/{txid}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            txid=quote(str(txid), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RawTransactionRead | None:
    if response.status_code == 200:
        response_200 = RawTransactionRead.from_dict(response.json())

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
) -> Response[Error | RawTransactionRead]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetRawTransactionChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | RawTransactionRead]:
    """Get a raw transaction

     The serialized transaction, confirmed or in the mempool. On mainnet it answers 501 `not_available`
    for now.

    Args:
        chain (GetRawTransactionChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RawTransactionRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        txid=txid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetRawTransactionChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | RawTransactionRead | None:
    """Get a raw transaction

     The serialized transaction, confirmed or in the mempool. On mainnet it answers 501 `not_available`
    for now.

    Args:
        chain (GetRawTransactionChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RawTransactionRead
    """

    return sync_detailed(
        chain=chain,
        network=network,
        txid=txid,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetRawTransactionChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | RawTransactionRead]:
    """Get a raw transaction

     The serialized transaction, confirmed or in the mempool. On mainnet it answers 501 `not_available`
    for now.

    Args:
        chain (GetRawTransactionChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RawTransactionRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        txid=txid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetRawTransactionChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | RawTransactionRead | None:
    """Get a raw transaction

     The serialized transaction, confirmed or in the mempool. On mainnet it answers 501 `not_available`
    for now.

    Args:
        chain (GetRawTransactionChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RawTransactionRead
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            txid=txid,
            client=client,
        )
    ).parsed
