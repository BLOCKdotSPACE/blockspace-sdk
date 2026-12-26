"""Every read of every capability (chain, analytics, wallet, fees) on every
network, through the public SDK client, against a live gateway.

One test per (network, operation): `test_<capability>[<network>-<operation>]`.
Operations that need an argument take a real one, found on the same network
through the SDK's own list reads (`Samples`). A read the gateway answers with
`404 capability_unavailable` (the contract's "not offered on this network")
or `501 not_available` ("not available on this network yet") is skipped
with that reason; so is one with no sample to read.
"""

import importlib
import inspect
from functools import cached_property

import pytest

from blockspace import OPERATIONS, BlockspaceError

pytestmark = pytest.mark.integration

NETWORKS = ("mainnet", "testnet4", "signet")
READ_GROUPS = ("chain", "analytics", "wallet", "fees")
NOT_OFFERED = {(404, "capability_unavailable"), (501, "not_available")}
# Reads whose sample need not have a row there: their 404 not_found means "none", not a fault.
MAY_BE_ABSENT = {"get_address_record"}


class Samples:
    """Real values on one network for the reads that take arguments (each looked up once)."""

    def __init__(self, net):
        self.net = net

    def _first(self, what, read, **kwargs):
        try:
            rows = read(**kwargs).data
        except BlockspaceError as e:
            if (e.status, e.code) in NOT_OFFERED:
                pytest.skip(f"no {what} sample on {self.net.name}: {e}")
            pytest.fail(f"cannot read a {what} sample on {self.net.name}: {e}")
        if not rows:
            pytest.skip(f"no {what} on {self.net.name} to read")
        return rows[0]

    @cached_property
    def block(self):
        return self._first("block", self.net.chain.list_blocks, limit=1)

    @cached_property
    def inscription(self):  # a transfer of an inscription: its id, txid, height and receiver
        return self._first("inscription", self.net.chain.list_transfers, protocol="inscription", limit=1)

    @property
    def address(self):
        if not self.inscription.to_address:
            pytest.skip(f"no address on {self.net.name} to read")
        return self.inscription.to_address

    @cached_property
    def asset(self):
        return self._first("rune asset", self.net.chain.list_assets, protocol="rune", limit=1)

    @cached_property
    def supply(self):
        return self._first("supply", self.net.chain.list_supply, limit=1)

    @cached_property
    def rune(self):
        return self._first("rune", self.net.chain.list_runes, limit=1)

    @cached_property
    def brc20(self):
        return self._first("BRC-20 token", self.net.chain.list_brc_20_tokens, limit=1)

    @cached_property
    def bitmap(self):
        return self._first("bitmap", self.net.chain.list_bitmaps, limit=1)

    @cached_property
    def source(self):
        return self._first("source", self.net.chain.list_sources, limit=1)

    @cached_property
    def census_block(self):
        return self._first("census block", self.net.analytics.list_census_blocks, limit=1)

    @cached_property
    def books_height(self):
        try:
            return self.net.analytics.get_analytics_summary().data.derive_height
        except BlockspaceError as e:
            if (e.status, e.code) in NOT_OFFERED:
                pytest.skip(f"no analytics height on {self.net.name}: {e}")
            pytest.fail(f"cannot read the analytics height on {self.net.name}: {e}")

    @cached_property
    def token(self):
        return self._first("token", self.net.analytics.list_tokens, limit=1)

    @cached_property
    def protocol(self):
        return self._first("protocol", self.net.analytics.list_protocols)

    @cached_property
    def collection(self):
        return self._first("collection", self.net.analytics.list_collections, limit=1)


def none(s):
    return {}


# Each read operation and its arguments on a network. The module-level check
# below keeps this in step with the contract: a new read fails collection
# (in CI too) until it is listed here.
READS = {
    # chain
    "list_blocks": none,
    "get_block": lambda s: {"block": s.block.hash_},
    "list_assets": none,
    "get_asset": lambda s: {"protocol": s.asset.protocol, "asset_id": s.asset.asset_id},
    "get_asset_supply": lambda s: {"protocol": s.supply.protocol, "asset_id": s.supply.asset_id},
    "list_asset_holders": lambda s: {"protocol": s.asset.protocol, "asset_id": s.asset.asset_id},
    "list_asset_transfers": lambda s: {"protocol": s.asset.protocol, "asset_id": s.asset.asset_id},
    "list_supply": none,
    "list_address_balances": lambda s: {"address": s.address},
    "list_transfers": none,
    "list_address_transfers": lambda s: {"address": s.address},
    "get_inscription": lambda s: {"inscription_id": s.inscription.asset_id},
    "list_inscription_children": lambda s: {"inscription_id": s.inscription.asset_id},
    "list_runes": none,
    "get_rune": lambda s: {"rune_id": s.rune.rune_id},
    "list_rune_holders": lambda s: {"rune_id": s.rune.rune_id},
    "list_brc_20_tokens": none,
    "get_brc_20_token": lambda s: {"tick": s.brc20.tick},
    "list_brc_20_transfers": none,
    "list_bitmaps": none,
    "get_bitmap": lambda s: {"bitmap_number": s.bitmap.bitmap_number},
    "list_bitmap_transfers": none,
    "list_sources": none,
    "get_source": lambda s: {"source": s.source.source},
    # analytics
    "get_analytics_summary": none,
    "get_analytics_growth": none,
    "get_analytics_frontier": none,
    "list_landmarks": none,
    "list_blockspace_blocks": none,
    "get_blockspace_block": lambda s: {"height": s.books_height},
    "get_blockspace_transaction": lambda s: {"height": s.books_height, "tx_index": 0},
    "list_protocols": none,
    "list_protocol_sources": lambda s: {"protocol": s.protocol.protocol},
    "list_protocol_coverage": none,
    "list_tokens": none,
    "get_token": lambda s: {"protocol": s.token.protocol, "ref": s.token.ref},
    "list_token_operations": lambda s: {"protocol": s.token.protocol, "ref": s.token.ref},
    "list_token_aliases": lambda s: {"label": s.token.name or s.token.ref},
    "list_token_ranking": none,
    "list_address_ranking": none,
    "list_address_ranking_coverage": none,
    "list_inscription_ranking": none,
    "list_heaviest_tokens": none,
    "list_sat_ranking": none,
    "list_collections": none,
    "get_collection": lambda s: {"collection_id": s.collection.collection_id},
    "get_inscription_record": lambda s: {"inscription_id": s.inscription.asset_id},
    "get_address_record": lambda s: {"address": s.address},
    "list_envelopes": none,
    "get_census_series": none,
    "list_census_blocks": none,
    "get_census_block": lambda s: {"height": s.census_block.height},
    "get_census_transaction": lambda s: {"height": s.census_block.height, "tx_index": 0},
    "list_census_residue": none,
    "lookup_census": lambda s: {"q": s.census_block.block_hash},
    # wallet
    "get_tip_header": none,
    "get_block_header": lambda s: {"height": s.block.height},
    "get_address_balance": lambda s: {"address": s.address},
    "list_address_utxos": lambda s: {"address": s.address},
    "list_address_history": lambda s: {"address": s.address},
    "list_address_mempool": lambda s: {"address": s.address},
    "get_raw_transaction": lambda s: {"txid": s.inscription.txid},
    "get_transaction_status": lambda s: {"txid": s.inscription.txid},
    "get_merkle_proof": lambda s: {"txid": s.inscription.txid, "height": s.inscription.block_height},
    "check_outpoints": lambda s: {"body": {"outpoints": [f"{s.inscription.txid}:0"]}},
    # fees
    "get_fees": none,
}

_drift = {n for n, o in OPERATIONS.items() if o.group in READ_GROUPS} ^ READS.keys()
assert not _drift, f"READS is out of step with the contract's read operations: {sorted(_drift)}"


@pytest.fixture(scope="session")
def samples(live_client):
    return {n: Samples(live_client.btc.network(n)) for n in NETWORKS}


@pytest.fixture
def read(live_client, samples):
    def run(network, op):
        spec = OPERATIONS[op]
        kwargs = READS[op](samples[network])
        module = importlib.import_module(f"blockspace._generated.api.{spec.group}.{spec.module}")
        if "limit" in inspect.signature(module._get_kwargs).parameters:
            kwargs.setdefault("limit", 2)
        call = getattr(getattr(live_client.btc.network(network), spec.group), op)
        try:
            answer = call(**kwargs)
        except BlockspaceError as e:
            if (e.status, e.code) in NOT_OFFERED:
                pytest.skip(f"{spec.group} is not offered on {network}: {e.message}")
            if op in MAY_BE_ABSENT and (e.status, e.code) == (404, "not_found"):
                pytest.skip(f"{op}: no row on {network} for the sample {kwargs}")
            raise
        assert answer is not None
        if spec.paged:
            assert isinstance(answer.data, list)

    return run


def cases(group):
    return [
        pytest.param(n, op, id=f"{n}-{op}") for n in NETWORKS for op in READS if OPERATIONS[op].group == group
    ]


@pytest.mark.parametrize("network,op", cases("chain"))
def test_chain(read, network, op):
    read(network, op)


@pytest.mark.parametrize("network,op", cases("analytics"))
def test_analytics(read, network, op):
    read(network, op)


@pytest.mark.parametrize("network,op", cases("wallet"))
def test_wallet(read, network, op):
    read(network, op)


@pytest.mark.parametrize("network,op", cases("fees"))
def test_fees(read, network, op):
    read(network, op)


@pytest.mark.parametrize("op", ["get_health", "get_open_api", "get_current_key"])
def test_platform(live_client, op):
    assert getattr(live_client.platform, op)() is not None
