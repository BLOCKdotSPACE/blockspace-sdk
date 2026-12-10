from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_outpoints_chain import (
    CheckOutpointsChain,
)
from ...models.check_outpoints_response_200 import CheckOutpointsResponse200
from ...models.error import Error
from ...models.network import Network
from ...models.outpoints_request import OutpointsRequest
from ...types import Response


def _get_kwargs(
    chain: CheckOutpointsChain,
    network: Network,
    *,
    body: OutpointsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/wallet/outpoints".format(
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
) -> CheckOutpointsResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CheckOutpointsResponse200.from_dict(response.json())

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
) -> Response[CheckOutpointsResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: CheckOutpointsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    body: OutpointsRequest,
) -> Response[CheckOutpointsResponse200 | Error]:
    """Check outpoints before spending

     Whether each output carries inscriptions or runes, so a wallet does not spend them as plain sats.
    Only `indexed: true` answers are definite. A read: a publishable key may call it. On mainnet it
    answers 501 `not_available` for now.

    Args:
        chain (CheckOutpointsChain):
        network (Network): A Bitcoin network.
        body (OutpointsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckOutpointsResponse200 | Error]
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
    chain: CheckOutpointsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    body: OutpointsRequest,
) -> CheckOutpointsResponse200 | Error | None:
    """Check outpoints before spending

     Whether each output carries inscriptions or runes, so a wallet does not spend them as plain sats.
    Only `indexed: true` answers are definite. A read: a publishable key may call it. On mainnet it
    answers 501 `not_available` for now.

    Args:
        chain (CheckOutpointsChain):
        network (Network): A Bitcoin network.
        body (OutpointsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckOutpointsResponse200 | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: CheckOutpointsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    body: OutpointsRequest,
) -> Response[CheckOutpointsResponse200 | Error]:
    """Check outpoints before spending

     Whether each output carries inscriptions or runes, so a wallet does not spend them as plain sats.
    Only `indexed: true` answers are definite. A read: a publishable key may call it. On mainnet it
    answers 501 `not_available` for now.

    Args:
        chain (CheckOutpointsChain):
        network (Network): A Bitcoin network.
        body (OutpointsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckOutpointsResponse200 | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: CheckOutpointsChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    body: OutpointsRequest,
) -> CheckOutpointsResponse200 | Error | None:
    """Check outpoints before spending

     Whether each output carries inscriptions or runes, so a wallet does not spend them as plain sats.
    Only `indexed: true` answers are definite. A read: a publishable key may call it. On mainnet it
    answers 501 `not_available` for now.

    Args:
        chain (CheckOutpointsChain):
        network (Network): A Bitcoin network.
        body (OutpointsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckOutpointsResponse200 | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
