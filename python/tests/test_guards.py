"""The test tiers' own safety: the mainnet guard, and the e2e tier's signing helpers."""

import base64

import httpx
import pytest

import btc_signing
import mainnet_guard
from blockspace import Client
from embit import script
from embit.script import Witness

pytestmark = pytest.mark.unit


@pytest.fixture
def violations(monkeypatch):
    """What this test trips stays out of the session's record (it would fail the session)."""
    seen: list[str] = []
    monkeypatch.setattr(mainnet_guard, "violations", seen)
    return seen


@pytest.mark.parametrize(
    "method,path",
    [
        ("POST", "/v1/btc/mainnet/broadcast"),
        ("POST", "/v1/btc/mainnet/broadcast/test"),
        ("POST", "/v1/btc/mainnet/broadcast/package"),
        ("POST", "/v1/btc/mainnet/psbt/inscriptions"),
        ("POST", "/v1/btc/mainnet/psbt/inscriptions/estimate"),
        ("POST", "/v1/btc/MainNet/broadcast"),
        ("PUT", "/v1/btc/mainnet/chain/blocks"),
        ("DELETE", "/v1/btc/mainnet/inscribe/media/1"),
        ("POST", "/v1/btc/mainnet/wallet/outpoints/../../broadcast"),
    ],
)
def test_guard_refuses_mainnet_writes(violations, method, path):
    with pytest.raises(mainnet_guard.MainnetWriteBlocked):
        mainnet_guard.check(httpx.Request(method, f"https://gw.test{path}"))
    assert len(violations) == 1


@pytest.mark.parametrize(
    "method,path",
    [
        ("GET", "/v1/btc/mainnet/chain/blocks"),
        ("HEAD", "/v1/btc/mainnet/fees"),
        ("POST", "/v1/btc/mainnet/wallet/outpoints"),
        ("POST", "/api/v1/btc/mainnet/wallet/outpoints"),
        ("POST", "/v1/btc/testnet4/broadcast"),
        ("POST", "/v1/btc/signet/psbt/inscriptions"),
        ("POST", "/v1/fund"),
    ],
)
def test_guard_lets_reads_and_test_network_writes_through(violations, method, path):
    mainnet_guard.check(httpx.Request(method, f"https://gw.test{path}"))
    assert violations == []


def test_guard_is_installed_for_every_client(violations):
    """Through the SDK, with nothing listening: the guard refuses before any connection."""
    with Client("http://127.0.0.1:9", key="bs_sec_test") as client:
        with pytest.raises(mainnet_guard.MainnetWriteBlocked):
            client.btc.mainnet.broadcast.broadcast_transactions(body={"transactions": [{"hex": "00"}]})
    with pytest.raises(mainnet_guard.MainnetWriteBlocked):
        httpx.post("http://127.0.0.1:9/v1/btc/mainnet/broadcast")
    assert len(violations) == 2


def test_bip322_message_construction():
    """BIP-322's own vectors: the to_spend txid for an address and message."""
    spk = script.address_to_scriptpubkey("bc1q9vza2e8x573nczrlzms0wvx3gsqjx7vavgkx0l")
    assert btc_signing.bip322_to_spend(spk, "").txid().hex() == "c5680aa69bb8d860bf82d4e9cd3504b55dde018de765a91bb566283c545a99a7"
    assert btc_signing.bip322_to_spend(spk, "Hello World").txid().hex() == "b79d196740ad5217771c1098fc4a4b51e0535c32236c71f1ea4d61a2d603352b"


def test_bip322_signature_is_one_schnorr_signature():
    key = btc_signing.Key(bytes(range(1, 33)))
    assert key.address.startswith("tb1p")
    witness = Witness.parse(base64.b64decode(btc_signing.bip322_sign(key, "Hello World")))
    assert [len(item) for item in witness.items] == [64]
