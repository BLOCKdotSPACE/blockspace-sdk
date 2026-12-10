from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    Self,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PsbtReveal")


@_attrs_define
class PsbtReveal:
    """
    Attributes:
        item_index (int):
        psbt (str): Unsigned reveal PSBT, base64.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        inscription_id (str): `<txid>i0`.
        commit_vout (int):
        commit_address (str): The P2TR address of the commit output this reveal spends.
        input_sats (int):
        postage_sats (int):
        fee_sats (int):
        vsize (int): Expected vsize once signed.
        recipient_address (str):
        leaf_version (Literal[192]):
        tap_leaf_script (str): Lowercase hex bytes.
        control_block (str): Lowercase hex bytes.
        leaf_hash (str): BIP341 hash of the inscription leaf; listed in the reveal's PSBT_IN_TAP_BIP32_DERIVATION.
    """

    item_index: int
    psbt: str
    txid: str
    inscription_id: str
    commit_vout: int
    commit_address: str
    input_sats: int
    postage_sats: int
    fee_sats: int
    vsize: int
    recipient_address: str
    leaf_version: Literal[192]
    tap_leaf_script: str
    control_block: str
    leaf_hash: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_index = self.item_index

        psbt = self.psbt

        txid = self.txid

        inscription_id = self.inscription_id

        commit_vout = self.commit_vout

        commit_address = self.commit_address

        input_sats = self.input_sats

        postage_sats = self.postage_sats

        fee_sats = self.fee_sats

        vsize = self.vsize

        recipient_address = self.recipient_address

        leaf_version = self.leaf_version

        tap_leaf_script = self.tap_leaf_script

        control_block = self.control_block

        leaf_hash = self.leaf_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item_index": item_index,
                "psbt": psbt,
                "txid": txid,
                "inscription_id": inscription_id,
                "commit_vout": commit_vout,
                "commit_address": commit_address,
                "input_sats": input_sats,
                "postage_sats": postage_sats,
                "fee_sats": fee_sats,
                "vsize": vsize,
                "recipient_address": recipient_address,
                "leaf_version": leaf_version,
                "tap_leaf_script": tap_leaf_script,
                "control_block": control_block,
                "leaf_hash": leaf_hash,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        item_index = d.pop("item_index")

        psbt = d.pop("psbt")

        txid = d.pop("txid")

        inscription_id = d.pop("inscription_id")

        commit_vout = d.pop("commit_vout")

        commit_address = d.pop("commit_address")

        input_sats = d.pop("input_sats")

        postage_sats = d.pop("postage_sats")

        fee_sats = d.pop("fee_sats")

        vsize = d.pop("vsize")

        recipient_address = d.pop("recipient_address")

        leaf_version = cast(Literal[192], d.pop("leaf_version"))
        if leaf_version != 192:
            raise ValueError(f"leaf_version must match const 192, got '{leaf_version}'")

        tap_leaf_script = d.pop("tap_leaf_script")

        control_block = d.pop("control_block")

        leaf_hash = d.pop("leaf_hash")

        psbt_reveal = cls(
            item_index=item_index,
            psbt=psbt,
            txid=txid,
            inscription_id=inscription_id,
            commit_vout=commit_vout,
            commit_address=commit_address,
            input_sats=input_sats,
            postage_sats=postage_sats,
            fee_sats=fee_sats,
            vsize=vsize,
            recipient_address=recipient_address,
            leaf_version=leaf_version,
            tap_leaf_script=tap_leaf_script,
            control_block=control_block,
            leaf_hash=leaf_hash,
        )

        psbt_reveal.additional_properties = d
        return psbt_reveal

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
