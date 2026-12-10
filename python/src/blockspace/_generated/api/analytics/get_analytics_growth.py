from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_analytics_growth_bucket import (
    GetAnalyticsGrowthBucket,
)
from ...models.get_analytics_growth_chain import (
    GetAnalyticsGrowthChain,
)
from ...models.growth_read import GrowthRead
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: GetAnalyticsGrowthChain,
    network: Network,
    *,
    bucket: GetAnalyticsGrowthBucket | Unset = 1000,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_bucket: int | Unset = UNSET
    if not isinstance(bucket, Unset):
        json_bucket = bucket

    params["bucket"] = json_bucket

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/growth".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GrowthRead | Resolving | None:
    if response.status_code == 200:
        response_200 = GrowthRead.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Resolving.from_dict(response.json())

        return response_202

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
) -> Response[Error | GrowthRead | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetAnalyticsGrowthChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    bucket: GetAnalyticsGrowthBucket | Unset = 1000,
) -> Response[Error | GrowthRead | Resolving]:
    """Growth series

     Cumulative chain bytes against attributed bytes per height bucket, clipped to the books' frontier.
    Analytics come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetAnalyticsGrowthChain):
        network (Network): A Bitcoin network.
        bucket (GetAnalyticsGrowthBucket | Unset):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GrowthRead | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        bucket=bucket,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetAnalyticsGrowthChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    bucket: GetAnalyticsGrowthBucket | Unset = 1000,
) -> Error | GrowthRead | Resolving | None:
    """Growth series

     Cumulative chain bytes against attributed bytes per height bucket, clipped to the books' frontier.
    Analytics come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetAnalyticsGrowthChain):
        network (Network): A Bitcoin network.
        bucket (GetAnalyticsGrowthBucket | Unset):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GrowthRead | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        bucket=bucket,
    ).parsed


async def asyncio_detailed(
    chain: GetAnalyticsGrowthChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    bucket: GetAnalyticsGrowthBucket | Unset = 1000,
) -> Response[Error | GrowthRead | Resolving]:
    """Growth series

     Cumulative chain bytes against attributed bytes per height bucket, clipped to the books' frontier.
    Analytics come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetAnalyticsGrowthChain):
        network (Network): A Bitcoin network.
        bucket (GetAnalyticsGrowthBucket | Unset):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GrowthRead | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        bucket=bucket,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetAnalyticsGrowthChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    bucket: GetAnalyticsGrowthBucket | Unset = 1000,
) -> Error | GrowthRead | Resolving | None:
    """Growth series

     Cumulative chain bytes against attributed bytes per height bucket, clipped to the books' frontier.
    Analytics come from the Blockspace books (BTI); figures are bounded by the books' frontier, which
    `as_of_height` reports. A figure not measured is null, never 0.

    Args:
        chain (GetAnalyticsGrowthChain):
        network (Network): A Bitcoin network.
        bucket (GetAnalyticsGrowthBucket | Unset):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GrowthRead | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            bucket=bucket,
        )
    ).parsed
