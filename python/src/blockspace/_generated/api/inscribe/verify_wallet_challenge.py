from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.test_network import TestNetwork
from ...models.verify_wallet_challenge_chain import (
    VerifyWalletChallengeChain,
)
from ...models.wallet_verified import WalletVerified
from ...models.wallet_verify_request import WalletVerifyRequest
from ...types import Response


def _get_kwargs(
    chain: VerifyWalletChallengeChain,
    network: TestNetwork,
    *,
    body: WalletVerifyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/inscribe/auth/verify".format(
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
) -> Error | WalletVerified | None:
    if response.status_code == 200:
        response_200 = WalletVerified.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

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
) -> Response[Error | WalletVerified]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: VerifyWalletChallengeChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: WalletVerifyRequest,
) -> Response[Error | WalletVerified]:
    """Finish Sign-In with Bitcoin

     Verifies the signed challenge. A wallet-only sign-in returns the user token for the other `inscribe`
    routes. Errors: `unknown_challenge` (404), `expired_challenge` (410), `signature_invalid` (401),
    `address_already_linked` (409).

    Args:
        chain (VerifyWalletChallengeChain):
        network (TestNetwork): A Bitcoin test network.
        body (WalletVerifyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WalletVerified]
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
    chain: VerifyWalletChallengeChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: WalletVerifyRequest,
) -> Error | WalletVerified | None:
    """Finish Sign-In with Bitcoin

     Verifies the signed challenge. A wallet-only sign-in returns the user token for the other `inscribe`
    routes. Errors: `unknown_challenge` (404), `expired_challenge` (410), `signature_invalid` (401),
    `address_already_linked` (409).

    Args:
        chain (VerifyWalletChallengeChain):
        network (TestNetwork): A Bitcoin test network.
        body (WalletVerifyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WalletVerified
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: VerifyWalletChallengeChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: WalletVerifyRequest,
) -> Response[Error | WalletVerified]:
    """Finish Sign-In with Bitcoin

     Verifies the signed challenge. A wallet-only sign-in returns the user token for the other `inscribe`
    routes. Errors: `unknown_challenge` (404), `expired_challenge` (410), `signature_invalid` (401),
    `address_already_linked` (409).

    Args:
        chain (VerifyWalletChallengeChain):
        network (TestNetwork): A Bitcoin test network.
        body (WalletVerifyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WalletVerified]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: VerifyWalletChallengeChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: WalletVerifyRequest,
) -> Error | WalletVerified | None:
    """Finish Sign-In with Bitcoin

     Verifies the signed challenge. A wallet-only sign-in returns the user token for the other `inscribe`
    routes. Errors: `unknown_challenge` (404), `expired_challenge` (410), `signature_invalid` (401),
    `address_already_linked` (409).

    Args:
        chain (VerifyWalletChallengeChain):
        network (TestNetwork): A Bitcoin test network.
        body (WalletVerifyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WalletVerified
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
