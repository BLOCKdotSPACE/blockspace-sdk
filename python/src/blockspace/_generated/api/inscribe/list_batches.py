from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.batch_page import BatchPage
from ...models.batch_status import BatchStatus
from ...models.error import Error
from ...models.list_batches_chain import ListBatchesChain
from ...models.test_network import TestNetwork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListBatchesChain,
    network: TestNetwork,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    status: BatchStatus | Unset = UNSET,
    stalled_minutes: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["stalled_minutes"] = stalled_minutes

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/inscribe/batches".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BatchPage | Error | None:
    if response.status_code == 200:
        response_200 = BatchPage.from_dict(response.json())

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
) -> Response[BatchPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListBatchesChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    status: BatchStatus | Unset = UNSET,
    stalled_minutes: int | Unset = UNSET,
) -> Response[BatchPage | Error]:
    """List my batches

     The end user's batches on this network, newest first.

    Args:
        chain (ListBatchesChain):
        network (TestNetwork): A Bitcoin test network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        status (BatchStatus | Unset): Forward-only: `pending` (waiting for funding) → `funded` →
            `committing` → `committed` → `revealing` → `completed`, or `failed`.
        stalled_minutes (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        status=status,
        stalled_minutes=stalled_minutes,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListBatchesChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    status: BatchStatus | Unset = UNSET,
    stalled_minutes: int | Unset = UNSET,
) -> BatchPage | Error | None:
    """List my batches

     The end user's batches on this network, newest first.

    Args:
        chain (ListBatchesChain):
        network (TestNetwork): A Bitcoin test network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        status (BatchStatus | Unset): Forward-only: `pending` (waiting for funding) → `funded` →
            `committing` → `committed` → `revealing` → `completed`, or `failed`.
        stalled_minutes (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchPage | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        offset=offset,
        status=status,
        stalled_minutes=stalled_minutes,
    ).parsed


async def asyncio_detailed(
    chain: ListBatchesChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    status: BatchStatus | Unset = UNSET,
    stalled_minutes: int | Unset = UNSET,
) -> Response[BatchPage | Error]:
    """List my batches

     The end user's batches on this network, newest first.

    Args:
        chain (ListBatchesChain):
        network (TestNetwork): A Bitcoin test network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        status (BatchStatus | Unset): Forward-only: `pending` (waiting for funding) → `funded` →
            `committing` → `committed` → `revealing` → `completed`, or `failed`.
        stalled_minutes (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchPage | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        status=status,
        stalled_minutes=stalled_minutes,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListBatchesChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    status: BatchStatus | Unset = UNSET,
    stalled_minutes: int | Unset = UNSET,
) -> BatchPage | Error | None:
    """List my batches

     The end user's batches on this network, newest first.

    Args:
        chain (ListBatchesChain):
        network (TestNetwork): A Bitcoin test network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        status (BatchStatus | Unset): Forward-only: `pending` (waiting for funding) → `funded` →
            `committing` → `committed` → `revealing` → `completed`, or `failed`.
        stalled_minutes (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchPage | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            offset=offset,
            status=status,
            stalled_minutes=stalled_minutes,
        )
    ).parsed
