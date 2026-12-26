"""One call per capability against the mock, through the network selector."""

import pytest

import blockspace
from blockspace import BlockspaceError, Client, models

pytestmark = pytest.mark.unit

PSBT_REQUEST = {
    "items": [
        {
            "content": "SGVsbG8sIEJsb2Nrc3BhY2Uh",
            "content_type": "text/plain;charset=utf-8",
            "recipient_address": "tb1plr5908qjdayaa5ehcxwy7hcur9glqafpvtt2v8c2nc24s4v5899seky47r",
        }
    ],
    "fee_rate": 2.5,
    "postage_sats": 546,
    "reveal_public_key": "466d7fcae563e5cb09a0d1870bb580344804617879a14949cf22285f1bae3f27",
    "funding": {
        "inputs": [
            {
                "txid": "3b7d0e6c9f1a2b4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4",
                "vout": 1,
                "value_sats": 25000,
                "script_pubkey": "51202a64b1ee3375f3bb4b367b8cb8384a47f73cf231717f827c6c6fbbf5aecf0c36",
                "tap_internal_key": "4f355bdcb7cc0af728ef3cceb9615d90684bb5b2ca5f859ab0f0b704075871aa",
            }
        ],
        "change_address": "tb1p9fjtrm3nwhemkjek0wxtswz2glmneu33w9lcylrvd7alttk0psmqds9pcj",
    },
}
ADDRESS = "bc1p5cyxnuxmeuwuvkwfem96lqzszd02n6xdcjrs20cac6yqjjwudpxqzhw5jh"


@pytest.fixture
def client(mock_url):
    with Client(mock_url, key="bs_sec_test", user_token="user-token", staff_token="staff-token") as c:
        yield c


def test_platform(client):
    assert isinstance(client.platform.get_health(), models.Health)
    assert client.platform.list_keys().data is not None


def test_chain(client):
    page = client.btc.mainnet.chain.list_blocks(limit=1)
    assert isinstance(page, models.BlockPage)
    assert page.data[0].height > 0
    assert page.next_.startswith("/v1/btc/mainnet/chain/blocks")


def test_analytics(client):
    assert client.btc.mainnet.analytics.get_analytics_summary().data is not None


def test_wallet(client):
    assert client.btc.mainnet.wallet.get_address_balance(address=ADDRESS).data is not None


def test_wallet_body_as_dict(client):
    answer = client.btc.testnet4.wallet.check_outpoints(
        body={"outpoints": ["3b7d0e6c9f1a2b4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4:1"]}
    )
    assert answer is not None


def test_fees(client):
    assert client.btc.signet.fees.get_fees().data is not None


def test_inscribe_on_test_network(client):
    assert client.btc.signet.inscribe.get_inscribe_user() is not None


def test_psbt_and_broadcast(client):
    plan = client.btc.testnet4.psbt_plan(PSBT_REQUEST)
    totals = plan.plan.totals
    assert plan.total_fee_sats == totals.commit_fee_sats + totals.reveal_fees_sats
    assert len(plan.unsigned_psbts) == 1 + len(plan.plan.reveals)

    seen = {}

    def signer(unsigned, p):
        seen["unsigned"] = unsigned
        return ["00" * 10] + unsigned[1:]  # a hex tx, then PSBTs as they are

    signed = plan.sign(signer)
    assert seen["unsigned"] == plan.unsigned_psbts
    result = plan.broadcast(signed)
    assert result.results[0].status in ("accepted", "already_known")


def test_signer_must_return_one_per_psbt(client):
    plan = client.btc.testnet4.psbt_plan(PSBT_REQUEST)
    with pytest.raises(ValueError):
        plan.sign(lambda unsigned, p: [])


def test_error_envelope(mock_url):
    with Client(mock_url) as anonymous:  # no key: 401 key_missing
        with pytest.raises(BlockspaceError) as err:
            anonymous.btc.mainnet.chain.list_blocks()
    assert err.value.status == 401
    assert err.value.code
    assert err.value.request_id


def test_public_routes_need_no_key(mock_url):
    with Client(mock_url) as anonymous:
        assert anonymous.platform.get_health() is not None


def test_exports():
    assert blockspace.Client is Client
