from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_merkle_proof_chain import (
    GetMerkleProofChain,
)
from ...models.merkle_proof_read import MerkleProofRead
from ...models.network import Network
from ...types import UNSET, Response


def _get_kwargs(
    chain: GetMerkleProofChain,
    network: Network,
    txid: str,
    *,
    height: int,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["height"] = height

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/wallet/transactions/{txid}/merkle-proof".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            txid=quote(str(txid), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MerkleProofRead | None:
    if response.status_code == 200:
        response_200 = MerkleProofRead.from_dict(response.json())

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
) -> Response[Error | MerkleProofRead]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetMerkleProofChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    height: int,
) -> Response[Error | MerkleProofRead]:
    """Get a transaction's merkle proof

     The merkle branch proving a confirmed transaction is in its block (SPV). On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (GetMerkleProofChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MerkleProofRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        txid=txid,
        height=height,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetMerkleProofChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    height: int,
) -> Error | MerkleProofRead | None:
    """Get a transaction's merkle proof

     The merkle branch proving a confirmed transaction is in its block (SPV). On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (GetMerkleProofChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MerkleProofRead
    """

    return sync_detailed(
        chain=chain,
        network=network,
        txid=txid,
        client=client,
        height=height,
    ).parsed


async def asyncio_detailed(
    chain: GetMerkleProofChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    height: int,
) -> Response[Error | MerkleProofRead]:
    """Get a transaction's merkle proof

     The merkle branch proving a confirmed transaction is in its block (SPV). On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (GetMerkleProofChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MerkleProofRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        txid=txid,
        height=height,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetMerkleProofChain,
    network: Network,
    txid: str,
    *,
    client: AuthenticatedClient | Client,
    height: int,
) -> Error | MerkleProofRead | None:
    """Get a transaction's merkle proof

     The merkle branch proving a confirmed transaction is in its block (SPV). On mainnet it answers 501
    `not_available` for now.

    Args:
        chain (GetMerkleProofChain):
        network (Network): A Bitcoin network.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        height (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MerkleProofRead
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            txid=txid,
            client=client,
            height=height,
        )
    ).parsed
