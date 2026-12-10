from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.census_block_kinds import CensusBlockKinds


T = TypeVar("T", bound="CensusBlock")


@_attrs_define
class CensusBlock:
    """
    Attributes:
        height (int):
        block_hash (str):
        time (int):
        n_tx (int):
        total_bytes (int):
        total_vbytes (int):
        total_weight (int):
        total_fees_sats (int):
        base_bytes (int):
        witness_bytes (int):
        data_payload (int):
        unexplained (int):
        residue_txs (int):
        rule_version (int):
        kinds (CensusBlockKinds | Unset):
    """

    height: int
    block_hash: str
    time: int
    n_tx: int
    total_bytes: int
    total_vbytes: int
    total_weight: int
    total_fees_sats: int
    base_bytes: int
    witness_bytes: int
    data_payload: int
    unexplained: int
    residue_txs: int
    rule_version: int
    kinds: CensusBlockKinds | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        block_hash = self.block_hash

        time = self.time

        n_tx = self.n_tx

        total_bytes = self.total_bytes

        total_vbytes = self.total_vbytes

        total_weight = self.total_weight

        total_fees_sats = self.total_fees_sats

        base_bytes = self.base_bytes

        witness_bytes = self.witness_bytes

        data_payload = self.data_payload

        unexplained = self.unexplained

        residue_txs = self.residue_txs

        rule_version = self.rule_version

        kinds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = self.kinds.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "block_hash": block_hash,
                "time": time,
                "n_tx": n_tx,
                "total_bytes": total_bytes,
                "total_vbytes": total_vbytes,
                "total_weight": total_weight,
                "total_fees_sats": total_fees_sats,
                "base_bytes": base_bytes,
                "witness_bytes": witness_bytes,
                "data_payload": data_payload,
                "unexplained": unexplained,
                "residue_txs": residue_txs,
                "rule_version": rule_version,
            }
        )
        if kinds is not UNSET:
            field_dict["kinds"] = kinds

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.census_block_kinds import CensusBlockKinds

        d = dict(src_dict)
        height = d.pop("height")

        block_hash = d.pop("block_hash")

        time = d.pop("time")

        n_tx = d.pop("n_tx")

        total_bytes = d.pop("total_bytes")

        total_vbytes = d.pop("total_vbytes")

        total_weight = d.pop("total_weight")

        total_fees_sats = d.pop("total_fees_sats")

        base_bytes = d.pop("base_bytes")

        witness_bytes = d.pop("witness_bytes")

        data_payload = d.pop("data_payload")

        unexplained = d.pop("unexplained")

        residue_txs = d.pop("residue_txs")

        rule_version = d.pop("rule_version")

        _kinds = d.pop("kinds", UNSET)
        kinds: CensusBlockKinds | Unset
        if isinstance(_kinds, Unset):
            kinds = UNSET
        else:
            kinds = CensusBlockKinds.from_dict(_kinds)

        census_block = cls(
            height=height,
            block_hash=block_hash,
            time=time,
            n_tx=n_tx,
            total_bytes=total_bytes,
            total_vbytes=total_vbytes,
            total_weight=total_weight,
            total_fees_sats=total_fees_sats,
            base_bytes=base_bytes,
            witness_bytes=witness_bytes,
            data_payload=data_payload,
            unexplained=unexplained,
            residue_txs=residue_txs,
            rule_version=rule_version,
            kinds=kinds,
        )

        census_block.additional_properties = d
        return census_block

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
