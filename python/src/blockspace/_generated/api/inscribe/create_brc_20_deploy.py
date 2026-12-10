from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.brc_20_deploy import Brc20Deploy
from ...models.create_brc_20_deploy_chain import (
    CreateBrc20DeployChain,
)
from ...models.create_brc_20_deploy_request import CreateBrc20DeployRequest
from ...models.error import Error
from ...models.test_network import TestNetwork
from ...types import Response


def _get_kwargs(
    chain: CreateBrc20DeployChain,
    network: TestNetwork,
    *,
    body: CreateBrc20DeployRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/inscribe/brc20/deploys".format(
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
) -> Brc20Deploy | Error | None:
    if response.status_code == 201:
        response_201 = Brc20Deploy.from_dict(response.json())

        return response_201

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
) -> Response[Brc20Deploy | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: CreateBrc20DeployChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: CreateBrc20DeployRequest,
) -> Response[Brc20Deploy | Error]:
    """Register a BRC-20 deploy

     Reserves a ticker and records a deploy intent for the end user. `409 ticker_taken` when the ticker
    exists on this network.

    Args:
        chain (CreateBrc20DeployChain):
        network (TestNetwork): A Bitcoin test network.
        body (CreateBrc20DeployRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Brc20Deploy | Error]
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
    chain: CreateBrc20DeployChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: CreateBrc20DeployRequest,
) -> Brc20Deploy | Error | None:
    """Register a BRC-20 deploy

     Reserves a ticker and records a deploy intent for the end user. `409 ticker_taken` when the ticker
    exists on this network.

    Args:
        chain (CreateBrc20DeployChain):
        network (TestNetwork): A Bitcoin test network.
        body (CreateBrc20DeployRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Brc20Deploy | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: CreateBrc20DeployChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: CreateBrc20DeployRequest,
) -> Response[Brc20Deploy | Error]:
    """Register a BRC-20 deploy

     Reserves a ticker and records a deploy intent for the end user. `409 ticker_taken` when the ticker
    exists on this network.

    Args:
        chain (CreateBrc20DeployChain):
        network (TestNetwork): A Bitcoin test network.
        body (CreateBrc20DeployRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Brc20Deploy | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: CreateBrc20DeployChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: CreateBrc20DeployRequest,
) -> Brc20Deploy | Error | None:
    """Register a BRC-20 deploy

     Reserves a ticker and records a deploy intent for the end user. `409 ticker_taken` when the ticker
    exists on this network.

    Args:
        chain (CreateBrc20DeployChain):
        network (TestNetwork): A Bitcoin test network.
        body (CreateBrc20DeployRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Brc20Deploy | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
