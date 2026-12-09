from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.funding_key_origin import FundingKeyOrigin


T = TypeVar("T", bound="FundingInput")


@_attrs_define
class FundingInput:
    """
    Attributes:
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        vout (int):
        value_sats (int):
        script_pubkey (str): Lowercase hex bytes.
        redeem_script (str | Unset): Lowercase hex bytes.
        tap_internal_key (str | Unset): A 32-byte x-only (BIP340) public key, lowercase hex.
        bip32_derivation (FundingKeyOrigin | Unset): Where a funding input's key comes from. Written into
            PSBT_IN_TAP_BIP32_DERIVATION (empty leaf-hash list) for a P2TR input and PSBT_IN_BIP32_DERIVATION otherwise;
            both are keyed by `public_key`.
        prev_tx (str | Unset): Lowercase hex bytes.
        sequence (int | Unset): nSequence. Absent means 0xfffffffd (4294967293), which signals RBF.
    """

    txid: str
    vout: int
    value_sats: int
    script_pubkey: str
    redeem_script: str | Unset = UNSET
    tap_internal_key: str | Unset = UNSET
    bip32_derivation: FundingKeyOrigin | Unset = UNSET
    prev_tx: str | Unset = UNSET
    sequence: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        vout = self.vout

        value_sats = self.value_sats

        script_pubkey = self.script_pubkey

        redeem_script = self.redeem_script

        tap_internal_key = self.tap_internal_key

        bip32_derivation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bip32_derivation, Unset):
            bip32_derivation = self.bip32_derivation.to_dict()

        prev_tx = self.prev_tx

        sequence = self.sequence

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "txid": txid,
                "vout": vout,
                "value_sats": value_sats,
                "script_pubkey": script_pubkey,
            }
        )
        if redeem_script is not UNSET:
            field_dict["redeem_script"] = redeem_script
        if tap_internal_key is not UNSET:
            field_dict["tap_internal_key"] = tap_internal_key
        if bip32_derivation is not UNSET:
            field_dict["bip32_derivation"] = bip32_derivation
        if prev_tx is not UNSET:
            field_dict["prev_tx"] = prev_tx
        if sequence is not UNSET:
            field_dict["sequence"] = sequence

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.funding_key_origin import FundingKeyOrigin

        d = dict(src_dict)
        txid = d.pop("txid")

        vout = d.pop("vout")

        value_sats = d.pop("value_sats")

        script_pubkey = d.pop("script_pubkey")

        redeem_script = d.pop("redeem_script", UNSET)

        tap_internal_key = d.pop("tap_internal_key", UNSET)

        _bip32_derivation = d.pop("bip32_derivation", UNSET)
        bip32_derivation: FundingKeyOrigin | Unset
        if isinstance(_bip32_derivation, Unset):
            bip32_derivation = UNSET
        else:
            bip32_derivation = FundingKeyOrigin.from_dict(_bip32_derivation)

        prev_tx = d.pop("prev_tx", UNSET)

        sequence = d.pop("sequence", UNSET)

        funding_input = cls(
            txid=txid,
            vout=vout,
            value_sats=value_sats,
            script_pubkey=script_pubkey,
            redeem_script=redeem_script,
            tap_internal_key=tap_internal_key,
            bip32_derivation=bip32_derivation,
            prev_tx=prev_tx,
            sequence=sequence,
        )

        return funding_input
