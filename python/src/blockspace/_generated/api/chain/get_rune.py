from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_rune_chain import GetRuneChain
from ...models.network import Network
from ...models.rune_read import RuneRead
from ...types import Response


def _get_kwargs(
    chain: GetRuneChain,
    network: Network,
    rune_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/runes/{rune_id}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            rune_id=quote(str(rune_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RuneRead | None:
    if response.status_code == 200:
        response_200 = RuneRead.from_dict(response.json())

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
) -> Response[Error | RuneRead]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetRuneChain,
    network: Network,
    rune_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | RuneRead]:
    """Get a rune

     One rune: terms and supply.

    Args:
        chain (GetRuneChain):
        network (Network): A Bitcoin network.
        rune_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RuneRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        rune_id=rune_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetRuneChain,
    network: Network,
    rune_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | RuneRead | None:
    """Get a rune

     One rune: terms and supply.

    Args:
        chain (GetRuneChain):
        network (Network): A Bitcoin network.
        rune_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RuneRead
    """

    return sync_detailed(
        chain=chain,
        network=network,
        rune_id=rune_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetRuneChain,
    network: Network,
    rune_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | RuneRead]:
    """Get a rune

     One rune: terms and supply.

    Args:
        chain (GetRuneChain):
        network (Network): A Bitcoin network.
        rune_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RuneRead]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        rune_id=rune_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetRuneChain,
    network: Network,
    rune_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | RuneRead | None:
    """Get a rune

     One rune: terms and supply.

    Args:
        chain (GetRuneChain):
        network (Network): A Bitcoin network.
        rune_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RuneRead
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            rune_id=rune_id,
            client=client,
        )
    ).parsed
