from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_collection_media_request import AddCollectionMediaRequest
from ...models.add_collection_media_result import AddCollectionMediaResult
from ...models.add_media_collection_items_chain import (
    AddMediaCollectionItemsChain,
)
from ...models.error import Error
from ...models.test_network import TestNetwork
from ...types import Response


def _get_kwargs(
    chain: AddMediaCollectionItemsChain,
    network: TestNetwork,
    collection_id: str,
    *,
    body: AddCollectionMediaRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/inscribe/collections/{collection_id}/media".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            collection_id=quote(str(collection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AddCollectionMediaResult | Error | None:
    if response.status_code == 200:
        response_200 = AddCollectionMediaResult.from_dict(response.json())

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
) -> Response[AddCollectionMediaResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: AddMediaCollectionItemsChain,
    network: TestNetwork,
    collection_id: str,
    *,
    client: AuthenticatedClient,
    body: AddCollectionMediaRequest,
) -> Response[AddCollectionMediaResult | Error]:
    """Add media to a collection

     Adds library items; items already in it are skipped. The media library belongs to the end user and
    is the same on both test networks.

    Args:
        chain (AddMediaCollectionItemsChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        body (AddCollectionMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddCollectionMediaResult | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        collection_id=collection_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: AddMediaCollectionItemsChain,
    network: TestNetwork,
    collection_id: str,
    *,
    client: AuthenticatedClient,
    body: AddCollectionMediaRequest,
) -> AddCollectionMediaResult | Error | None:
    """Add media to a collection

     Adds library items; items already in it are skipped. The media library belongs to the end user and
    is the same on both test networks.

    Args:
        chain (AddMediaCollectionItemsChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        body (AddCollectionMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddCollectionMediaResult | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        collection_id=collection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: AddMediaCollectionItemsChain,
    network: TestNetwork,
    collection_id: str,
    *,
    client: AuthenticatedClient,
    body: AddCollectionMediaRequest,
) -> Response[AddCollectionMediaResult | Error]:
    """Add media to a collection

     Adds library items; items already in it are skipped. The media library belongs to the end user and
    is the same on both test networks.

    Args:
        chain (AddMediaCollectionItemsChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        body (AddCollectionMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddCollectionMediaResult | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        collection_id=collection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: AddMediaCollectionItemsChain,
    network: TestNetwork,
    collection_id: str,
    *,
    client: AuthenticatedClient,
    body: AddCollectionMediaRequest,
) -> AddCollectionMediaResult | Error | None:
    """Add media to a collection

     Adds library items; items already in it are skipped. The media library belongs to the end user and
    is the same on both test networks.

    Args:
        chain (AddMediaCollectionItemsChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        body (AddCollectionMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddCollectionMediaResult | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            collection_id=collection_id,
            client=client,
            body=body,
        )
    ).parsed
