from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_token_aliases_chain import (
    ListTokenAliasesChain,
)
from ...models.network import Network
from ...models.resolving import Resolving
from ...models.token_alias_page import TokenAliasPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListTokenAliasesChain,
    network: Network,
    *,
    label: str,
    protocol: str | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["label"] = label

    params["protocol"] = protocol

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/aliases".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Resolving | TokenAliasPage | None:
    if response.status_code == 200:
        response_200 = TokenAliasPage.from_dict(response.json())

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
) -> Response[Error | Resolving | TokenAliasPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListTokenAliasesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    label: str,
    protocol: str | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[Error | Resolving | TokenAliasPage]:
    """Resolve token aliases

     Find tokens by another label (a name, a ticker, an old reference). Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokenAliasesChain):
        network (Network): A Bitcoin network.
        label (str):
        protocol (str | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Resolving | TokenAliasPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        label=label,
        protocol=protocol,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListTokenAliasesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    label: str,
    protocol: str | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Error | Resolving | TokenAliasPage | None:
    """Resolve token aliases

     Find tokens by another label (a name, a ticker, an old reference). Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokenAliasesChain):
        network (Network): A Bitcoin network.
        label (str):
        protocol (str | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Resolving | TokenAliasPage
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        label=label,
        protocol=protocol,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    chain: ListTokenAliasesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    label: str,
    protocol: str | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[Error | Resolving | TokenAliasPage]:
    """Resolve token aliases

     Find tokens by another label (a name, a ticker, an old reference). Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokenAliasesChain):
        network (Network): A Bitcoin network.
        label (str):
        protocol (str | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Resolving | TokenAliasPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        label=label,
        protocol=protocol,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListTokenAliasesChain,
    network: Network,
    *,
    client: AuthenticatedClient | Client,
    label: str,
    protocol: str | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Error | Resolving | TokenAliasPage | None:
    """Resolve token aliases

     Find tokens by another label (a name, a ticker, an old reference). Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (ListTokenAliasesChain):
        network (Network): A Bitcoin network.
        label (str):
        protocol (str | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Resolving | TokenAliasPage
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            label=label,
            protocol=protocol,
            limit=limit,
            offset=offset,
        )
    ).parsed
