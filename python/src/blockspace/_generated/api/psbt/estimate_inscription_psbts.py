from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.estimate_inscription_psbts_chain import (
    EstimateInscriptionPsbtsChain,
)
from ...models.network import Network
from ...models.psbt_estimate import PsbtEstimate
from ...models.psbt_estimate_request import PsbtEstimateRequest
from ...types import Response


def _get_kwargs(
    chain: EstimateInscriptionPsbtsChain,
    network: Network,
    *,
    body: PsbtEstimateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/psbt/inscriptions/estimate".format(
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
) -> Error | PsbtEstimate | None:
    if response.status_code == 200:
        response_200 = PsbtEstimate.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Error | PsbtEstimate]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: EstimateInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtEstimateRequest,
) -> Response[Error | PsbtEstimate]:
    """Estimate the cost of a client-signed inscription

     What `POST …/psbt/inscriptions` would cost for these items, before the
    caller has chosen its funding inputs: the sats the commit transaction
    must send to the commit outputs, plus its own fee for
    `funding_input_count` inputs of `funding_input_type` and one change
    output of `change_address_type`, by the same fee rules as the build
    route. Use it to pick UTXOs. Nothing is built or stored.

    Args:
        chain (EstimateInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PsbtEstimate]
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
    chain: EstimateInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtEstimateRequest,
) -> Error | PsbtEstimate | None:
    """Estimate the cost of a client-signed inscription

     What `POST …/psbt/inscriptions` would cost for these items, before the
    caller has chosen its funding inputs: the sats the commit transaction
    must send to the commit outputs, plus its own fee for
    `funding_input_count` inputs of `funding_input_type` and one change
    output of `change_address_type`, by the same fee rules as the build
    route. Use it to pick UTXOs. Nothing is built or stored.

    Args:
        chain (EstimateInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PsbtEstimate
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: EstimateInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtEstimateRequest,
) -> Response[Error | PsbtEstimate]:
    """Estimate the cost of a client-signed inscription

     What `POST …/psbt/inscriptions` would cost for these items, before the
    caller has chosen its funding inputs: the sats the commit transaction
    must send to the commit outputs, plus its own fee for
    `funding_input_count` inputs of `funding_input_type` and one change
    output of `change_address_type`, by the same fee rules as the build
    route. Use it to pick UTXOs. Nothing is built or stored.

    Args:
        chain (EstimateInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PsbtEstimate]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: EstimateInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtEstimateRequest,
) -> Error | PsbtEstimate | None:
    """Estimate the cost of a client-signed inscription

     What `POST …/psbt/inscriptions` would cost for these items, before the
    caller has chosen its funding inputs: the sats the commit transaction
    must send to the commit outputs, plus its own fee for
    `funding_input_count` inputs of `funding_input_type` and one change
    output of `change_address_type`, by the same fee rules as the build
    route. Use it to pick UTXOs. Nothing is built or stored.

    Args:
        chain (EstimateInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtEstimateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PsbtEstimate
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
