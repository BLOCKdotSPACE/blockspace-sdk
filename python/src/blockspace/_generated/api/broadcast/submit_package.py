from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.broadcast_request import BroadcastRequest
from ...models.error import Error
from ...models.network import Network
from ...models.submit_package_chain import (
    SubmitPackageChain,
)
from ...models.submit_package_result import SubmitPackageResult
from ...types import Response


def _get_kwargs(
    chain: SubmitPackageChain,
    network: Network,
    *,
    body: BroadcastRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/broadcast/package".format(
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
) -> Error | SubmitPackageResult | None:
    if response.status_code == 200:
        response_200 = SubmitPackageResult.from_dict(response.json())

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
) -> Response[Error | SubmitPackageResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: SubmitPackageChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Response[Error | SubmitPackageResult]:
    """Submit a package (submitpackage)

     Submits 1 to 25 signed transactions as one package (bitcoind
    `submitpackage`): a child with its unconfirmed parents, parents
    first, so a low-fee parent is accepted together with the child that
    pays for it (CPFP) instead of being refused on its own.

    On success every entry is `accepted` and `replaced_transactions`
    lists what the package replaced. When the node rejects the package,
    `422 tx_rejected` carries `details.reason` and the per-entry
    `details.results` (`rejected` entries with the node's `reason`).

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (D5).

    Args:
        chain (SubmitPackageChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitPackageResult]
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
    chain: SubmitPackageChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Error | SubmitPackageResult | None:
    """Submit a package (submitpackage)

     Submits 1 to 25 signed transactions as one package (bitcoind
    `submitpackage`): a child with its unconfirmed parents, parents
    first, so a low-fee parent is accepted together with the child that
    pays for it (CPFP) instead of being refused on its own.

    On success every entry is `accepted` and `replaced_transactions`
    lists what the package replaced. When the node rejects the package,
    `422 tx_rejected` carries `details.reason` and the per-entry
    `details.results` (`rejected` entries with the node's `reason`).

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (D5).

    Args:
        chain (SubmitPackageChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitPackageResult
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: SubmitPackageChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Response[Error | SubmitPackageResult]:
    """Submit a package (submitpackage)

     Submits 1 to 25 signed transactions as one package (bitcoind
    `submitpackage`): a child with its unconfirmed parents, parents
    first, so a low-fee parent is accepted together with the child that
    pays for it (CPFP) instead of being refused on its own.

    On success every entry is `accepted` and `replaced_transactions`
    lists what the package replaced. When the node rejects the package,
    `422 tx_rejected` carries `details.reason` and the per-entry
    `details.results` (`rejected` entries with the node's `reason`).

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (D5).

    Args:
        chain (SubmitPackageChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubmitPackageResult]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: SubmitPackageChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: BroadcastRequest,
) -> Error | SubmitPackageResult | None:
    """Submit a package (submitpackage)

     Submits 1 to 25 signed transactions as one package (bitcoind
    `submitpackage`): a child with its unconfirmed parents, parents
    first, so a low-fee parent is accepted together with the child that
    pays for it (CPFP) instead of being refused on its own.

    On success every entry is `accepted` and `replaced_transactions`
    lists what the package replaced. When the node rejects the package,
    `422 tx_rejected` carries `details.reason` and the per-entry
    `details.results` (`rejected` entries with the node's `reason`).

    Test networks only for now: mainnet answers `501 not_available`
    without calling the node (D5).

    Args:
        chain (SubmitPackageChain):
        network (Network): A Bitcoin network.
        body (BroadcastRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubmitPackageResult
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
