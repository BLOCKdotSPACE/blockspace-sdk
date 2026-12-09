from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.batch_detail import BatchDetail
from ...models.error import Error
from ...models.get_batch_chain import GetBatchChain
from ...models.test_network import TestNetwork
from ...types import Response


def _get_kwargs(
    chain: GetBatchChain,
    network: TestNetwork,
    batch_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/inscribe/batches/{batch_id}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            batch_id=quote(str(batch_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BatchDetail | Error | None:
    if response.status_code == 200:
        response_200 = BatchDetail.from_dict(response.json())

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
) -> Response[BatchDetail | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetBatchChain,
    network: TestNetwork,
    batch_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[BatchDetail | Error]:
    """Get a batch

     One batch with its items, payments and commit transaction.

    Args:
        chain (GetBatchChain):
        network (TestNetwork): A Bitcoin test network.
        batch_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchDetail | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        batch_id=batch_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetBatchChain,
    network: TestNetwork,
    batch_id: str,
    *,
    client: AuthenticatedClient,
) -> BatchDetail | Error | None:
    """Get a batch

     One batch with its items, payments and commit transaction.

    Args:
        chain (GetBatchChain):
        network (TestNetwork): A Bitcoin test network.
        batch_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchDetail | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        batch_id=batch_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetBatchChain,
    network: TestNetwork,
    batch_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[BatchDetail | Error]:
    """Get a batch

     One batch with its items, payments and commit transaction.

    Args:
        chain (GetBatchChain):
        network (TestNetwork): A Bitcoin test network.
        batch_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchDetail | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        batch_id=batch_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetBatchChain,
    network: TestNetwork,
    batch_id: str,
    *,
    client: AuthenticatedClient,
) -> BatchDetail | Error | None:
    """Get a batch

     One batch with its items, payments and commit transaction.

    Args:
        chain (GetBatchChain):
        network (TestNetwork): A Bitcoin test network.
        batch_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchDetail | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            batch_id=batch_id,
            client=client,
        )
    ).parsed
