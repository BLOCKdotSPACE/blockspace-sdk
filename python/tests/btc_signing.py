"""Throwaway test-network keys for the e2e tier, and what they sign (embit).

Addresses are made for the test networks only (`tb1p…`: testnet4 and signet
share the prefix); a key lives for one test run and holds treasury coins only.
"""

from __future__ import annotations

import base64
import os

from embit import ec, script
from embit.finalizer import finalize_psbt
from embit.hashes import tagged_hash
from embit.networks import NETWORKS
from embit.psbt import PSBT
from embit.script import Script, Witness
from embit.transaction import SIGHASH, Transaction, TransactionInput, TransactionOutput

TEST_NETWORK = NETWORKS["test"]


class Key:
    """A fresh P2TR key (BIP86 tweak, no script tree)."""

    def __init__(self, secret: bytes | None = None) -> None:
        self.prv = ec.PrivateKey(secret or os.urandom(32))
        self.pub = self.prv.get_public_key()
        self.script_pubkey = script.p2tr(self.pub)
        self.address: str = self.script_pubkey.address(TEST_NETWORK)

    @property
    def xonly_hex(self) -> str:
        return str(self.pub.xonly().hex())

    def __repr__(self) -> str:
        return f"<Key {self.address}>"  # never the secret


def sign_psbt(psbt_b64: str, key: Key) -> str:
    """Sign every input `key` can sign (key path or a leaf naming it), finalize, return raw hex."""
    psbt = PSBT.from_string(psbt_b64)
    for i, inp in enumerate(psbt.inputs):
        if not psbt.sign_input_with_tapkey(key.prv, i):
            raise ValueError(f"input {i} is not {key.address}'s to sign")
        if inp.final_scriptwitness is None:  # script path: signature, leaf script, control block
            (control, leaf), sig = next(iter(inp.taproot_scripts.items())), next(iter(inp.taproot_sigs.values()))
            inp.final_scriptwitness = Witness([sig, leaf[:-1], control])
    tx = finalize_psbt(psbt)
    if tx is None:
        raise ValueError("the PSBT did not finalize")
    return str(tx.serialize().hex())


def bip322_to_spend(script_pubkey: Script, message: str) -> Transaction:
    msg_hash = tagged_hash("BIP0322-signed-message", message.encode())
    return Transaction(
        version=0,
        locktime=0,
        vin=[TransactionInput(b"\x00" * 32, 0xFFFFFFFF, script_sig=Script(b"\x00\x20" + msg_hash), sequence=0)],
        vout=[TransactionOutput(0, script_pubkey)],
    )


def bip322_sign(key: Key, message: str) -> str:
    """BIP-322 simple signature (base64 witness) of `message` by a P2TR key."""
    to_spend = bip322_to_spend(key.script_pubkey, message)
    to_sign = Transaction(
        version=0,
        locktime=0,
        vin=[TransactionInput(to_spend.txid(), 0, sequence=0)],
        vout=[TransactionOutput(0, Script(b"\x6a"))],
    )
    digest = to_sign.sighash_taproot(0, [key.script_pubkey], [0], sighash=SIGHASH.DEFAULT)
    sig = key.prv.taproot_tweak(b"").schnorr_sign(digest).serialize()
    return base64.b64encode(Witness([sig]).serialize()).decode()
