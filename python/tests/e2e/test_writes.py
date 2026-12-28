"""The write flows through the public SDK client, on testnet4 and signet only.

Per network, in order (each test is one capability; a later one uses what an
earlier fixture made, so a broken step errors the steps after it):

  wallet     a fresh P2TR key is funded by the treasury; the wallet reads see it
  psbt       estimate, then unsigned commit and reveal PSBTs from that coin
  broadcast  dry run (testmempoolaccept), broadcast, idempotent re-broadcast
  inscribe   Sign-In with Bitcoin (BIP-322), a server-keyed batch, its payment

inscribe signs in as BLOCKSPACE_USER_TOKEN's user when set (see `signed_in`).
Keys are throwaway (tests/btc_signing.py). The coins come from the testnet
treasury (TREASURY_URL, TREASURY_TOKEN; skipped when unset), which has no
mainnet entry; mainnet_guard refuses a mainnet write anyway.
"""

import base64
import os
import time
from decimal import Decimal

import httpx
import pytest

from blockspace import BlockspaceError
from btc_signing import Key, bip322_sign, sign_psbt

pytestmark = pytest.mark.e2e

TREASURY_NETWORKS = {"testnet4": "btc-testnet4", "signet": "btc-signet"}
WRITE_NETWORKS = tuple(TREASURY_NETWORKS)

FUND_SATS = 20_000
POSTAGE_SATS = 546
CONTENT = base64.b64encode(b"blockspace-sdk e2e").decode()
CONTENT_TYPE = "text/plain;charset=utf-8"


@pytest.fixture(scope="session")
def treasury():
    """`fund(network, address, sats) -> txid`, one treasury payment."""
    url, token = os.environ.get("TREASURY_URL"), os.environ.get("TREASURY_TOKEN")
    if not url or not token:
        pytest.skip("set TREASURY_URL and TREASURY_TOKEN to fund the e2e flows")
    with httpx.Client(base_url=url, headers={"Authorization": f"Bearer {token}"}, timeout=90) as http:

        def fund(network, address, sats):
            body = {"network": TREASURY_NETWORKS[network], "address": address, "amount": str(Decimal(sats).scaleb(-8))}
            r = http.post("/v1/fund", json=body)
            assert r.is_success, f"treasury answered {r.status_code}: {r.text[:300]}"
            return r.json()["txid"]

        yield fund


def wait_for(what, probe, timeout=180.0, every=3.0):
    """Poll `probe` until it returns something truthy; fail after `timeout` seconds."""
    deadline = time.monotonic() + timeout
    while True:
        if found := probe():
            return found
        if time.monotonic() > deadline:
            pytest.fail(f"gave up after {timeout:.0f} s waiting for {what}")
        time.sleep(every)


@pytest.fixture(scope="module", params=WRITE_NETWORKS)
def network(request):
    assert request.param != "mainnet"
    return request.param


@pytest.fixture(scope="module")
def net(live_client, network):
    return live_client.btc.network(network)


@pytest.fixture(scope="module")
def wallet_key(network):
    return Key()


@pytest.fixture(scope="module")
def reveal_key(network):
    return Key()


@pytest.fixture(scope="module")
def fee_rate(net):
    fees = net.fees.get_fees().data
    return max(fees.normal, fees.minimum, 1.0)


@pytest.fixture(scope="module")
def funding(net, network, wallet_key, treasury):
    """The treasury's output to the fresh key, once the wallet reads list it."""
    txid = treasury(network, wallet_key.address, FUND_SATS)

    def utxo():
        rows = net.wallet.list_address_utxos(address=wallet_key.address).data
        return next((u for u in rows if u.txid == txid), None)

    return wait_for(f"the treasury payment {txid} in the wallet's UTXOs", utxo)


def test_wallet_lists_funded_utxo(funding):
    assert funding.value_sats == FUND_SATS


def test_wallet_balance_counts_funding(net, wallet_key, funding):
    balance = net.wallet.get_address_balance(address=wallet_key.address).data
    assert balance.confirmed_sats + balance.unconfirmed_sats == FUND_SATS


def test_wallet_history_has_funding_tx(net, wallet_key, funding):
    assert funding.txid in [t.txid for t in net.wallet.list_address_history(address=wallet_key.address).data]


def test_wallet_raw_transaction_pays_the_key(net, wallet_key, funding):
    raw = net.wallet.get_raw_transaction(txid=funding.txid).data
    assert wallet_key.script_pubkey.data.hex() in raw.hex_


def test_wallet_checks_funded_outpoint(net, funding):
    outpoint = f"{funding.txid}:{funding.vout}"
    results = net.wallet.check_outpoints(body={"outpoints": [outpoint]}).data.results
    assert [r.outpoint for r in results] == [outpoint]


def _items(recipient):
    return [{"content": CONTENT, "content_type": CONTENT_TYPE, "recipient_address": recipient}]


def test_psbt_estimates_inscription(net, wallet_key, fee_rate):
    estimate = net.psbt.estimate_inscription_psbts(
        body={
            "items": _items(wallet_key.address),
            "fee_rate": fee_rate,
            "postage_sats": POSTAGE_SATS,
            "funding_input_type": "p2tr",
            "funding_input_count": 1,
            "change_address_type": "p2tr",
        }
    )
    assert POSTAGE_SATS < estimate.required_sats < FUND_SATS


@pytest.fixture(scope="module")
def plan(net, wallet_key, reveal_key, fee_rate, funding):
    return net.psbt_plan(
        {
            "items": _items(wallet_key.address),
            "fee_rate": fee_rate,
            "postage_sats": POSTAGE_SATS,
            "reveal_public_key": reveal_key.xonly_hex,
            "funding": {
                "inputs": [
                    {
                        "txid": funding.txid,
                        "vout": funding.vout,
                        "value_sats": funding.value_sats,
                        "script_pubkey": wallet_key.script_pubkey.data.hex(),
                        "tap_internal_key": wallet_key.xonly_hex,
                    }
                ],
                "change_address": wallet_key.address,
            },
        }
    )


def test_psbt_builds_commit_and_reveal(plan, funding):
    assert len(plan.unsigned_psbts) == 2
    assert plan.required_sats <= funding.value_sats  # commit outputs plus commit fee
    assert plan.inscription_ids == [f"{plan.plan.reveals[0].txid}i0"]


@pytest.fixture(scope="module")
def signed(plan, wallet_key, reveal_key):
    return plan.sign(lambda unsigned, _plan: [sign_psbt(unsigned[0], wallet_key), sign_psbt(unsigned[1], reveal_key)])


def test_broadcast_dry_run_allows_signed_inscription(net, signed):
    results = net.broadcast.test_transactions(body={"transactions": [{"hex": h} for h in signed]}).results
    assert [r.allowed for r in results] == [True, True], [r.to_dict() for r in results]


@pytest.fixture(scope="module")
def broadcasted(plan, signed):
    return plan.broadcast(signed)


def test_broadcast_sends_commit_then_reveal(plan, broadcasted):
    assert [r.txid for r in broadcasted.results] == [plan.plan.commit.txid, plan.plan.reveals[0].txid]
    assert {r.status for r in broadcasted.results} <= {"accepted", "already_known"}


def test_broadcast_is_idempotent(plan, signed, broadcasted):
    assert [r.status for r in plan.broadcast(signed).results] == ["already_known"] * 2


def test_wallet_sees_broadcast_reveal(net, plan, broadcasted):
    txid = plan.plan.reveals[0].txid

    def status():
        try:
            return net.wallet.get_transaction_status(txid=txid)
        except BlockspaceError as e:
            if e.status == 404:
                return None
            raise

    assert wait_for(f"the reveal {txid} in the wallet reads", status, timeout=60)


@pytest.fixture(scope="module")
def signed_in(live_client, net, wallet_key):
    """Sign-In with Bitcoin, then the network as the end user.

    With BLOCKSPACE_USER_TOKEN (an end user's token) the wallet is linked to
    that user; without it the sign-in is wallet-only, which works only where
    the ledger allows wallet-only users, and its token covers batches only.
    """
    user_token = os.environ.get("BLOCKSPACE_USER_TOKEN")
    signer = live_client.with_user_token(user_token) if user_token else live_client
    on = signer.btc.network(net.name)
    challenge = on.inscribe.create_wallet_challenge(body={"kind": "unisat", "address": wallet_key.address})
    verified = on.inscribe.verify_wallet_challenge(
        body={
            "challenge_id": str(challenge.challenge_id),
            "address": wallet_key.address,
            "signature": bip322_sign(wallet_key, challenge.message),
        }
    )
    user = signer if user_token else live_client.with_user_token(verified.token)
    yield verified, user.btc.network(net.name), bool(user_token)
    user.close()  # made here either way; live_client stays open


def test_inscribe_signs_in_with_bitcoin(signed_in, wallet_key):
    verified, _, linked = signed_in
    assert verified.address == wallet_key.address
    assert linked or verified.token


def test_inscribe_knows_the_user(signed_in, wallet_key):
    _, user_net, linked = signed_in
    if not linked:
        pytest.skip("a wallet-only token covers batches only; set BLOCKSPACE_USER_TOKEN")
    assert wallet_key.address in user_net.inscribe.get_inscribe_user().addresses


@pytest.fixture(scope="module")
def batch(signed_in, wallet_key, fee_rate):
    _, user_net, _ = signed_in
    return user_net.inscribe.create_batch(
        body={"items": _items(wallet_key.address), "fee_rate": fee_rate, "postage_sats": POSTAGE_SATS}
    )


def test_inscribe_creates_batch(batch):
    assert batch.status == "pending"
    assert batch.payment_address.startswith("tb1")
    assert 0 < batch.total_required_sats < FUND_SATS


def test_inscribe_lists_batches(signed_in, batch):
    _, user_net, _ = signed_in
    assert batch.id in [b.id for b in user_net.inscribe.list_batches().data]
    assert user_net.inscribe.get_batch(batch_id=batch.id).id == batch.id


def test_inscribe_counts_batches(signed_in, batch):
    _, user_net, linked = signed_in
    if not linked:
        pytest.skip("a wallet-only token covers batches only; set BLOCKSPACE_USER_TOKEN")
    assert user_net.inscribe.get_batch_stats().pending >= 1


def test_inscribe_batch_sees_its_payment(signed_in, network, batch, treasury):
    _, user_net, _ = signed_in
    txid = treasury(network, batch.payment_address, batch.total_required_sats)

    # The ledger funds a batch at 1 confirmation, so the status is not the payment signal.
    def seen():
        current = user_net.inscribe.get_batch(batch_id=batch.id)
        paid = any(p.txid == txid for p in current.payments)
        return current if paid or current.status != "pending" else None

    current = wait_for(f"batch {batch.id} to see the payment {txid}", seen, every=10)
    assert current.status != "failed", current.failed_reason
    assert sum(p.value_sats for p in current.payments if p.txid == txid) >= batch.total_required_sats
