from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.broadcast_request import BroadcastRequest
from ...models.broadcast_result import BroadcastResult
from ...models.broadcast_transactions_chain import (
    BroadcastTransactionsChain,
)
from ...models.error import Error
from ...models.network import Network
from ...types import Response


def _get_kwargs(
    chain: BroadcastTransactionsChain,
    network: Network,
    *,
    body: BroadcastRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/broadcast".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BroadcastResult | Error | None:
    if response.status_code == 200:
        response_200 = BroadcastResult.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[BroadcastResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: BroadcastTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Response[BroadcastResult | Error]:
    """Broadcast signed transactions

     Sends 1 to 25 fully signed transactions to the network, in the given
    order (parents first: a commit before its reveals). Each entry is
    either a raw transaction (`hex`) or a finalized PSBT (`psbt`, base64),
    never both. Processing stops at the first rejection; that entry is
    reported in a `422 tx_rejected` error with the results so far, and the
    entries after it are not sent.

    Broadcasting is idempotent by txid: a transaction the node already
    has (in the mempool or confirmed) is reported as `already_known`,
    not as an error. It is still handed to the node again, which
    re-announces a mempool transaction to its peers.

    Mainnet broadcast has a tighter rate limit than the test networks.

    Args:
        chain (BroadcastTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BroadcastResult | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: BroadcastTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> BroadcastResult | Error | None:
    """Broadcast signed transactions

     Sends 1 to 25 fully signed transactions to the network, in the given
    order (parents first: a commit before its reveals). Each entry is
    either a raw transaction (`hex`) or a finalized PSBT (`psbt`, base64),
    never both. Processing stops at the first rejection; that entry is
    reported in a `422 tx_rejected` error with the results so far, and the
    entries after it are not sent.

    Broadcasting is idempotent by txid: a transaction the node already
    has (in the mempool or confirmed) is reported as `already_known`,
    not as an error. It is still handed to the node again, which
    re-announces a mempool transaction to its peers.

    Mainnet broadcast has a tighter rate limit than the test networks.

    Args:
        chain (BroadcastTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BroadcastResult | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: BroadcastTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Response[BroadcastResult | Error]:
    """Broadcast signed transactions

     Sends 1 to 25 fully signed transactions to the network, in the given
    order (parents first: a commit before its reveals). Each entry is
    either a raw transaction (`hex`) or a finalized PSBT (`psbt`, base64),
    never both. Processing stops at the first rejection; that entry is
    reported in a `422 tx_rejected` error with the results so far, and the
    entries after it are not sent.

    Broadcasting is idempotent by txid: a transaction the node already
    has (in the mempool or confirmed) is reported as `already_known`,
    not as an error. It is still handed to the node again, which
    re-announces a mempool transaction to its peers.

    Mainnet broadcast has a tighter rate limit than the test networks.

    Args:
        chain (BroadcastTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BroadcastResult | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: BroadcastTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> BroadcastResult | Error | None:
    """Broadcast signed transactions

     Sends 1 to 25 fully signed transactions to the network, in the given
    order (parents first: a commit before its reveals). Each entry is
    either a raw transaction (`hex`) or a finalized PSBT (`psbt`, base64),
    never both. Processing stops at the first rejection; that entry is
    reported in a `422 tx_rejected` error with the results so far, and the
    entries after it are not sent.

    Broadcasting is idempotent by txid: a transaction the node already
    has (in the mempool or confirmed) is reported as `already_known`,
    not as an error. It is still handed to the node again, which
    re-announces a mempool transaction to its peers.

    Mainnet broadcast has a tighter rate limit than the test networks.

    Args:
        chain (BroadcastTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BroadcastResult | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
