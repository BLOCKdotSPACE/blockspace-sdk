from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.media_item import MediaItem
from ...models.test_network import TestNetwork
from ...models.upload_media_chain import UploadMediaChain
from ...models.upload_media_request import UploadMediaRequest
from ...types import Response


def _get_kwargs(
    chain: UploadMediaChain,
    network: TestNetwork,
    *,
    body: UploadMediaRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/inscribe/media".format(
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
) -> Error | MediaItem | None:
    if response.status_code == 201:
        response_201 = MediaItem.from_dict(response.json())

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
) -> Response[Error | MediaItem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: UploadMediaChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: UploadMediaRequest,
) -> Response[Error | MediaItem]:
    """Upload media

     Adds a file to the end user's library, for use as `media_id` in a batch. The media library belongs
    to the end user and is the same on both test networks.

    Args:
        chain (UploadMediaChain):
        network (TestNetwork): A Bitcoin test network.
        body (UploadMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MediaItem]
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
    chain: UploadMediaChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: UploadMediaRequest,
) -> Error | MediaItem | None:
    """Upload media

     Adds a file to the end user's library, for use as `media_id` in a batch. The media library belongs
    to the end user and is the same on both test networks.

    Args:
        chain (UploadMediaChain):
        network (TestNetwork): A Bitcoin test network.
        body (UploadMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MediaItem
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: UploadMediaChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: UploadMediaRequest,
) -> Response[Error | MediaItem]:
    """Upload media

     Adds a file to the end user's library, for use as `media_id` in a batch. The media library belongs
    to the end user and is the same on both test networks.

    Args:
        chain (UploadMediaChain):
        network (TestNetwork): A Bitcoin test network.
        body (UploadMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MediaItem]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: UploadMediaChain,
    network: TestNetwork,
    *,
    client: AuthenticatedClient,
    body: UploadMediaRequest,
) -> Error | MediaItem | None:
    """Upload media

     Adds a file to the end user's library, for use as `media_id` in a batch. The media library belongs
    to the end user and is the same on both test networks.

    Args:
        chain (UploadMediaChain):
        network (TestNetwork): A Bitcoin test network.
        body (UploadMediaRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MediaItem
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
