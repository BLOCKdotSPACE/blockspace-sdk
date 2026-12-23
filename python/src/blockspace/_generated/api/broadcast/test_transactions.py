from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.broadcast_request import BroadcastRequest
from ...models.error import Error
from ...models.network import Network
from ...models.test_transactions_chain import (
    TestTransactionsChain,
)
from ...models.test_transactions_result import TestTransactionsResult
from ...types import Response


def _get_kwargs(
    chain: TestTransactionsChain,
    network: Network,
    *,
    body: BroadcastRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/broadcast/test".format(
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
) -> Error | TestTransactionsResult | None:
    if response.status_code == 200:
        response_200 = TestTransactionsResult.from_dict(response.json())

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
) -> Response[Error | TestTransactionsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: TestTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Response[Error | TestTransactionsResult]:
    """Dry-run transactions (testmempoolaccept)

     Asks the node whether 1 to 25 signed transactions would be accepted
    into its mempool, without broadcasting anything (bitcoind
    `testmempoolaccept`). Several entries are evaluated as one package,
    parents first. Each result says `allowed`; a refusal carries the
    node's `reject_reason`.

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (the mainnet broadcast user may call
    `sendrawtransaction` alone, D5).

    Args:
        chain (TestTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TestTransactionsResult]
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
    chain: TestTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Error | TestTransactionsResult | None:
    """Dry-run transactions (testmempoolaccept)

     Asks the node whether 1 to 25 signed transactions would be accepted
    into its mempool, without broadcasting anything (bitcoind
    `testmempoolaccept`). Several entries are evaluated as one package,
    parents first. Each result says `allowed`; a refusal carries the
    node's `reject_reason`.

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (the mainnet broadcast user may call
    `sendrawtransaction` alone, D5).

    Args:
        chain (TestTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TestTransactionsResult
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: TestTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Response[Error | TestTransactionsResult]:
    """Dry-run transactions (testmempoolaccept)

     Asks the node whether 1 to 25 signed transactions would be accepted
    into its mempool, without broadcasting anything (bitcoind
    `testmempoolaccept`). Several entries are evaluated as one package,
    parents first. Each result says `allowed`; a refusal carries the
    node's `reject_reason`.

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (the mainnet broadcast user may call
    `sendrawtransaction` alone, D5).

    Args:
        chain (TestTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TestTransactionsResult]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: TestTransactionsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Error | TestTransactionsResult | None:
    """Dry-run transactions (testmempoolaccept)

     Asks the node whether 1 to 25 signed transactions would be accepted
    into its mempool, without broadcasting anything (bitcoind
    `testmempoolaccept`). Several entries are evaluated as one package,
    parents first. Each result says `allowed`; a refusal carries the
    node's `reject_reason`.

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (the mainnet broadcast user may call
    `sendrawtransaction` alone, D5).

    Args:
        chain (TestTransactionsChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TestTransactionsResult
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
