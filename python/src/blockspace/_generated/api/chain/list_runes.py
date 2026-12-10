from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_runes_chain import ListRunesChain
from ...models.network import Network
from ...models.rune_page import RunePage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListRunesChain,
    network: Network,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    name: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["name"] = name

    params["from_height"] = from_height

    params["to_height"] = to_height

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/runes".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RunePage | None:
    if response.status_code == 200:
        response_200 = RunePage.from_dict(response.json())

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
) -> Response[Error | RunePage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListRunesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    name: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Response[Error | RunePage]:
    """List runes

     Etched runes with their terms, in etching order.

    Args:
        chain (ListRunesChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        name (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RunePage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        name=name,
        from_height=from_height,
        to_height=to_height,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListRunesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    name: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Error | RunePage | None:
    """List runes

     Etched runes with their terms, in etching order.

    Args:
        chain (ListRunesChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        name (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RunePage
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        limit=limit,
        offset=offset,
        name=name,
        from_height=from_height,
        to_height=to_height,
    ).parsed


async def asyncio_detailed(
    chain: ListRunesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    name: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Response[Error | RunePage]:
    """List runes

     Etched runes with their terms, in etching order.

    Args:
        chain (ListRunesChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        name (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RunePage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        limit=limit,
        offset=offset,
        name=name,
        from_height=from_height,
        to_height=to_height,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListRunesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    name: str | Unset = UNSET,
    from_height: int | Unset = UNSET,
    to_height: int | Unset = UNSET,
) -> Error | RunePage | None:
    """List runes

     Etched runes with their terms, in etching order.

    Args:
        chain (ListRunesChain):
        network (Network): A Bitcoin network.
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        name (str | Unset):
        from_height (int | Unset):
        to_height (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RunePage
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            limit=limit,
            offset=offset,
            name=name,
            from_height=from_height,
            to_height=to_height,
        )
    ).parsed
