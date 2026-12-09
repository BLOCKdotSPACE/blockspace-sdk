"""Client-signed inscribing: unsigned PSBTs from the platform, signatures from the app.

    plan = client.btc.testnet4.psbt_plan(request)
    print(plan.total_fee_sats)            # commit fee + every reveal fee
    signed = plan.sign(my_signer)         # the app's wallet signs; the SDK holds no key
    result = plan.broadcast(signed)       # commit first, then the reveals

A signer is any callable `signer(unsigned_psbts, plan) -> signed`, taking the
base64 PSBTs in broadcast order (commit, then one reveal per item) and
returning one finalized PSBT (base64) or signed raw transaction (hex) each, in
the same order.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING

from ._generated.models import BroadcastResult, PsbtInscriptionPlan

if TYPE_CHECKING:
    from ._surface import NetworkApi

Signer = Callable[[list[str], "PsbtPlan"], Sequence[str]]
_HEX = re.compile(r"^(?:[0-9a-fA-F]{2})+$")


class PsbtPlan:
    def __init__(self, network: NetworkApi, plan: PsbtInscriptionPlan) -> None:
        self.network = network
        self.plan = plan

    @property
    def total_fee_sats(self) -> int:
        """Every fee the inscription pays: the commit fee plus all reveal fees."""
        return self.plan.totals.commit_fee_sats + self.plan.totals.reveal_fees_sats

    @property
    def required_sats(self) -> int:
        return self.plan.totals.required_sats

    @property
    def unsigned_psbts(self) -> list[str]:
        """Base64 PSBTs in broadcast order: the commit, then each reveal."""
        return [self.plan.commit.psbt, *(r.psbt for r in self.plan.reveals)]

    @property
    def inscription_ids(self) -> list[str]:
        return [r.inscription_id for r in self.plan.reveals]

    def sign(self, signer: Signer) -> list[str]:
        unsigned = self.unsigned_psbts
        signed = list(signer(list(unsigned), self))
        if len(signed) != len(unsigned):
            raise ValueError(f"signer returned {len(signed)} transactions for {len(unsigned)} PSBTs")
        return signed

    def broadcast(self, signed: Sequence[str]) -> BroadcastResult:
        """Broadcast signed transactions (hex) or finalized PSBTs (base64), in order."""
        txs = [{"hex": s} if _HEX.match(s) else {"psbt": s} for s in signed]
        result: BroadcastResult = self.network.broadcast.broadcast_transactions(body={"transactions": txs})
        return result
