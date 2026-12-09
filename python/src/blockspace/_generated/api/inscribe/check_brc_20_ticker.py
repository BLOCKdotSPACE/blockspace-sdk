from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_brc_20_ticker_chain import (
    CheckBrc20TickerChain,
)
from ...models.error import Error
from ...models.test_network import TestNetwork
from ...models.ticker_check import TickerCheck
from ...types import Response


def _get_kwargs(
    chain: CheckBrc20TickerChain,
    network: TestNetwork,
    ticker: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/{chain}/{network}/inscribe/brc20/tickers/{ticker}".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
            ticker=quote(str(ticker), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TickerCheck | None:
    if response.status_code == 200:
        response_200 = TickerCheck.from_dict(response.json())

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
) -> Response[Error | TickerCheck]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: CheckBrc20TickerChain,
    network: TestNetwork,
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | TickerCheck]:
    """Check a BRC-20 ticker

     Whether a ticker is already deployed through the ledger on this network. Needs no user token.

    Args:
        chain (CheckBrc20TickerChain):
        network (TestNetwork): A Bitcoin test network.
        ticker (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TickerCheck]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        ticker=ticker,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: CheckBrc20TickerChain,
    network: TestNetwork,
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> Error | TickerCheck | None:
    """Check a BRC-20 ticker

     Whether a ticker is already deployed through the ledger on this network. Needs no user token.

    Args:
        chain (CheckBrc20TickerChain):
        network (TestNetwork): A Bitcoin test network.
        ticker (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TickerCheck
    """

    return sync_detailed(
        chain=chain,
        network=network,
        ticker=ticker,
        client=client,
    ).parsed


async def asyncio_detailed(
    chain: CheckBrc20TickerChain,
    network: TestNetwork,
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | TickerCheck]:
    """Check a BRC-20 ticker

     Whether a ticker is already deployed through the ledger on this network. Needs no user token.

    Args:
        chain (CheckBrc20TickerChain):
        network (TestNetwork): A Bitcoin test network.
        ticker (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TickerCheck]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        ticker=ticker,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: CheckBrc20TickerChain,
    network: TestNetwork,
    ticker: str,
    *,
    client: AuthenticatedClient,
) -> Error | TickerCheck | None:
    """Check a BRC-20 ticker

     Whether a ticker is already deployed through the ledger on this network. Needs no user token.

    Args:
        chain (CheckBrc20TickerChain):
        network (TestNetwork): A Bitcoin test network.
        ticker (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TickerCheck
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            ticker=ticker,
            client=client,
        )
    ).parsed
