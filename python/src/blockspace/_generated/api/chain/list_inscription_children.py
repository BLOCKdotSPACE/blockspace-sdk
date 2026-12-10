from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.inscription_child_page import InscriptionChildPage
from ...models.list_inscription_children_chain import (
    ListInscriptionChildrenChain,
)
from ...models.network import Network
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chain: ListInscriptionChildrenChain,
    network: Network,
    inscription_id: str,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/chain/inscriptions/{inscription_id}/children".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            inscription_id=quote(str(inscription_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | InscriptionChildPage | None:
    if response.status_code == 200:
        response_200 = InscriptionChildPage.from_dict(response.json())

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
) -> Response[Error | InscriptionChildPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: ListInscriptionChildrenChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[Error | InscriptionChildPage]:
    """List an inscription's children

     Inscriptions that name this one as a parent, oldest first.

    Args:
        chain (ListInscriptionChildrenChain):
        network (Network): A Bitcoin network.
        inscription_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InscriptionChildPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        inscription_id=inscription_id,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: ListInscriptionChildrenChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Error | InscriptionChildPage | None:
    """List an inscription's children

     Inscriptions that name this one as a parent, oldest first.

    Args:
        chain (ListInscriptionChildrenChain):
        network (Network): A Bitcoin network.
        inscription_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InscriptionChildPage
    """

    return sync_detailed(
        chain=chain,
        network=network,
        inscription_id=inscription_id,
        client=client,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    chain: ListInscriptionChildrenChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[Error | InscriptionChildPage]:
    """List an inscription's children

     Inscriptions that name this one as a parent, oldest first.

    Args:
        chain (ListInscriptionChildrenChain):
        network (Network): A Bitcoin network.
        inscription_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InscriptionChildPage]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        inscription_id=inscription_id,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: ListInscriptionChildrenChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Error | InscriptionChildPage | None:
    """List an inscription's children

     Inscriptions that name this one as a parent, oldest first.

    Args:
        chain (ListInscriptionChildrenChain):
        network (Network): A Bitcoin network.
        inscription_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InscriptionChildPage
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            inscription_id=inscription_id,
            client=client,
            limit=limit,
            offset=offset,
        )
    ).parsed
