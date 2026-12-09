from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_inscription_record_chain import (
    GetInscriptionRecordChain,
)
from ...models.inscription_record_read import InscriptionRecordRead
from ...models.network import Network
from ...models.resolving import Resolving
from ...types import Response


def _get_kwargs(
    chain: GetInscriptionRecordChain,
    network: Network,
    inscription_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/analytics/inscriptions/{inscription_id}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            inscription_id=quote(str(inscription_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | InscriptionRecordRead | Resolving | None:
    if response.status_code == 200:
        response_200 = InscriptionRecordRead.from_dict(response.json())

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
) -> Response[Error | InscriptionRecordRead | Resolving]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: GetInscriptionRecordChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | InscriptionRecordRead | Resolving]:
    """Get an inscription's record

     One inscription: its content record, sat, owner and rank by bytes. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (GetInscriptionRecordChain):
        network (Network): A Bitcoin network.
        inscription_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InscriptionRecordRead | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        inscription_id=inscription_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: GetInscriptionRecordChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | InscriptionRecordRead | Resolving | None:
    """Get an inscription's record

     One inscription: its content record, sat, owner and rank by bytes. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (GetInscriptionRecordChain):
        network (Network): A Bitcoin network.
        inscription_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InscriptionRecordRead | Resolving
    """

    return sync_detailed(
        chain=chain,
        network=network,
        inscription_id=inscription_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: GetInscriptionRecordChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | InscriptionRecordRead | Resolving]:
    """Get an inscription's record

     One inscription: its content record, sat, owner and rank by bytes. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (GetInscriptionRecordChain):
        network (Network): A Bitcoin network.
        inscription_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InscriptionRecordRead | Resolving]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        inscription_id=inscription_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: GetInscriptionRecordChain,
    network: Network,
    inscription_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | InscriptionRecordRead | Resolving | None:
    """Get an inscription's record

     One inscription: its content record, sat, owner and rank by bytes. Analytics come from the
    Blockspace books (BTI); figures are bounded by the books' frontier, which `as_of_height` reports. A
    figure not measured is null, never 0.

    Args:
        chain (GetInscriptionRecordChain):
        network (Network): A Bitcoin network.
        inscription_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InscriptionRecordRead | Resolving
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            inscription_id=inscription_id,
            client=client,
        )
    ).parsed
