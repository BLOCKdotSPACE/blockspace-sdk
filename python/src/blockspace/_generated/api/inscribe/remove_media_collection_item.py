from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.remove_media_collection_item_chain import (
    RemoveMediaCollectionItemChain,
)
from ...models.test_network import TestNetwork
from ...types import Response


def _get_kwargs(
    chain: RemoveMediaCollectionItemChain,
    network: TestNetwork,
    collection_id: str,
    media_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/{chain}/{network}/inscribe/collections/{collection_id}/media/{media_id}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            collection_id=quote(str(collection_id), safe=""),
            media_id=quote(str(media_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: RemoveMediaCollectionItemChain,
    network: TestNetwork,
    collection_id: str,
    media_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error]:
    """Remove media from a collection

     Removes one item from the collection; it stays in the library. The media library belongs to the end
    user and is the same on both test networks.

    Args:
        chain (RemoveMediaCollectionItemChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        media_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        collection_id=collection_id,
        media_id=media_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: RemoveMediaCollectionItemChain,
    network: TestNetwork,
    collection_id: str,
    media_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | None:
    """Remove media from a collection

     Removes one item from the collection; it stays in the library. The media library belongs to the end
    user and is the same on both test networks.

    Args:
        chain (RemoveMediaCollectionItemChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        media_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        chain=chain,
        network=network,
        collection_id=collection_id,
        media_id=media_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: RemoveMediaCollectionItemChain,
    network: TestNetwork,
    collection_id: str,
    media_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error]:
    """Remove media from a collection

     Removes one item from the collection; it stays in the library. The media library belongs to the end
    user and is the same on both test networks.

    Args:
        chain (RemoveMediaCollectionItemChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        media_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        collection_id=collection_id,
        media_id=media_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: RemoveMediaCollectionItemChain,
    network: TestNetwork,
    collection_id: str,
    media_id: str,
    *,
    client: AuthenticatedClient,
) -> Any | Error | None:
    """Remove media from a collection

     Removes one item from the collection; it stays in the library. The media library belongs to the end
    user and is the same on both test networks.

    Args:
        chain (RemoveMediaCollectionItemChain):
        network (TestNetwork): A Bitcoin test network.
        collection_id (str):
        media_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            collection_id=collection_id,
            media_id=media_id,
            client=client,
        )
    ).parsed
