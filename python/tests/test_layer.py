"""Network selection, retries, paging and errors, with a scripted transport."""

import json

import httpx
import pytest

from blockspace import BlockspaceError, Client, ResolvingTimeout

PAGE = {"as_of_height": 1, "freshness": [], "total": None}


def block(h):
    return {"height": h, "hash": "00" * 32, "parent_hash": "00" * 32, "seen_at": "2026-12-09T21:14:02Z"}


def scripted(*answers):
    """A client whose transport answers in order and records the requests."""
    seen = []
    queue = list(answers)

    def handle(request):
        seen.append(request)
        status, body, headers = queue.pop(0)
        return httpx.Response(status, content=json.dumps(body).encode(), headers={"content-type": "application/json", **headers})

    sleeps = []
    client = Client(
        "http://sdk.test",
        key="bs_pub_k",
        user_token="tok",
        sleep=sleeps.append,
        max_resolve_wait=10,
        httpx_args={"transport": httpx.MockTransport(handle)},
    )
    return client, seen, sleeps


RESOLVING = (202, {"status": "resolving", "retry_after": 3, "request_id": "r"}, {"Retry-After": "3"})
LANDMARKS = (200, {**PAGE, "data": [], "next": None}, {})


def test_no_default_network():
    client, _, _ = scripted()
    with pytest.raises(AttributeError):
        client.chain  # noqa: B018
    with pytest.raises(ValueError):
        client.btc.network("regtest")
    assert client.btc.network("signet").name == "signet"


def test_inscribe_not_on_mainnet():
    client, _, _ = scripted()
    with pytest.raises(AttributeError):
        client.btc.mainnet.inscribe  # noqa: B018
    with pytest.raises(AttributeError):
        client.btc.mainnet.chain.no_such_operation  # noqa: B018
    assert "list_blocks" in dir(client.btc.mainnet.chain)


def test_path_and_headers():
    client, seen, _ = scripted((200, {**PAGE, "data": [], "next": None}, {}), (200, {"data": [], "next": None}, {}))
    client.btc.testnet4.chain.list_blocks(limit=5)
    assert seen[0].url.path == "/v1/btc/testnet4/chain/blocks"
    assert seen[0].url.params["limit"] == "5"
    assert seen[0].headers["X-Blockspace-Key"] == "bs_pub_k"
    assert "Authorization" not in seen[0].headers  # the bearer goes only where it is asked for
    client.btc.signet.inscribe.list_batches()
    assert seen[1].headers["Authorization"] == "Bearer tok"


def test_with_user_token():
    client, _, _ = scripted()
    other = client.with_user_token("other")
    assert other._bearer_http._headers["Authorization"] == "Bearer other"
    assert client._bearer_http._headers["Authorization"] == "Bearer tok"


def test_retries_202_after_retry_after():
    client, seen, sleeps = scripted(RESOLVING, RESOLVING, LANDMARKS)
    assert client.btc.mainnet.analytics.list_landmarks() is not None
    assert len(seen) == 3
    assert sleeps == [3.0, 3.0]


def test_retry_is_bounded():
    client, seen, sleeps = scripted(RESOLVING, RESOLVING, RESOLVING, RESOLVING, LANDMARKS)
    with pytest.raises(ResolvingTimeout) as err:
        client.btc.mainnet.analytics.list_landmarks()
    assert err.value.code == "resolving"
    assert sum(sleeps) <= 10
    assert len(seen) == 4  # 3 + 3 + 3 = 9 s waited; a fourth wait would pass 10


def test_pagination_follows_next_until_null():
    client, seen, _ = scripted(
        (200, {**PAGE, "data": [block(3), block(2)], "next": "/v1/btc/mainnet/chain/blocks?limit=2&cursor=c1"}, {}),
        RESOLVING,
        (200, {**PAGE, "data": [block(1)], "next": None}, {}),
    )
    heights = [b.height for b in client.btc.mainnet.chain.list_blocks.iter(limit=2)]
    assert heights == [3, 2, 1]
    assert seen[1].url.params["cursor"] == "c1"
    assert seen[1].headers["X-Blockspace-Key"] == "bs_pub_k"


def test_iter_only_on_list_routes():
    client, _, _ = scripted()
    with pytest.raises(TypeError):
        list(client.btc.mainnet.chain.get_block.iter(block="1"))


def test_error_envelope_fields():
    client, _, _ = scripted(
        (429, {"error": {"code": "rate_limited", "message": "slow down", "request_id": "req_1", "details": {"limit": 5}}}, {"Retry-After": "7"})
    )
    with pytest.raises(BlockspaceError) as err:
        client.btc.mainnet.fees.get_fees()
    e = err.value
    assert (e.status, e.code, e.request_id, e.details, e.retry_after) == (429, "rate_limited", "req_1", {"limit": 5}, 7.0)


def test_error_without_envelope():
    client, _, _ = scripted((502, "bad gateway", {}))
    with pytest.raises(BlockspaceError) as err:
        client.btc.mainnet.fees.get_fees()
    assert err.value.code == "http_502"
