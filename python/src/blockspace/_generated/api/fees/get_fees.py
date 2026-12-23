from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.fees_read import FeesRead
from ...models.get_fees_chain import GetFeesChain
from ...models.network import Network
from ...types import Response


def _get_kwargs(
    chain: GetFeesChain,
    network: Network,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/fees".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | FeesRead | None:
    if response.status_code == 200:
        response_200 = FeesRead.from_dict(response.json())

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
) -> Response[Error | FeesRead]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetFeesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | FeesRead]:
    """Get fee rates

     Fee-rate tiers in sat/vB, from the network's own fee estimator (its mempool backend, or on a private
    signet the node's floor with estimated=false).

    Args:
        chain (GetFeesChain):
        network (Network): A Bitcoin network.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FeesRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetFeesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
) -> Error | FeesRead | None:
    """Get fee rates

     Fee-rate tiers in sat/vB, from the network's own fee estimator (its mempool backend, or on a private
    signet the node's floor with estimated=false).

    Args:
        chain (GetFeesChain):
        network (Network): A Bitcoin network.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FeesRead
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetFeesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | FeesRead]:
    """Get fee rates

     Fee-rate tiers in sat/vB, from the network's own fee estimator (its mempool backend, or on a private
    signet the node's floor with estimated=false).

    Args:
        chain (GetFeesChain):
        network (Network): A Bitcoin network.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FeesRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetFeesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
) -> Error | FeesRead | None:
    """Get fee rates

     Fee-rate tiers in sat/vB, from the network's own fee estimator (its mempool backend, or on a private
    signet the node's floor with estimated=false).

    Args:
        chain (GetFeesChain):
        network (Network): A Bitcoin network.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FeesRead
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
        )
    ).parsed
