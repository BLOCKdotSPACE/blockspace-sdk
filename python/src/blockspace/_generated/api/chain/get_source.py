from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_source_chain import GetSourceChain
from ...models.network import Network
from ...models.source_read import SourceRead
from ...types import Response


def _get_kwargs(
    chain: GetSourceChain,
    network: Network,
    source: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/sources/{source}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            source=quote(str(source), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SourceRead | None:
    if response.status_code == 200:
        response_200 = SourceRead.from_dict(response.json())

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
) -> Response[Error | SourceRead]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetSourceChain,
    network: Network,
    source: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SourceRead]:
    """Get an indexer source

     One indexer source.

    Args:
        chain (GetSourceChain):
        network (Network): A Bitcoin network.
        source (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        source=source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetSourceChain,
    network: Network,
    source: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SourceRead | None:
    """Get an indexer source

     One indexer source.

    Args:
        chain (GetSourceChain):
        network (Network): A Bitcoin network.
        source (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceRead
    """

    return sync_detailed(
        chain=chain,
        network=network,
        source=source,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetSourceChain,
    network: Network,
    source: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SourceRead]:
    """Get an indexer source

     One indexer source.

    Args:
        chain (GetSourceChain):
        network (Network): A Bitcoin network.
        source (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SourceRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        source=source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetSourceChain,
    network: Network,
    source: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SourceRead | None:
    """Get an indexer source

     One indexer source.

    Args:
        chain (GetSourceChain):
        network (Network): A Bitcoin network.
        source (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SourceRead
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            source=source,
            client=client,
        )
    ).parsed
