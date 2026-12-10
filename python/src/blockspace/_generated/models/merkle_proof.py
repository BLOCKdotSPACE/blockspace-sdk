from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MerkleProof")


@_attrs_define
class MerkleProof:
    """
    Attributes:
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        block_height (int):
        position (int):
        merkle (list[str]):
    """

    txid: str
    block_height: int
    position: int
    merkle: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        block_height = self.block_height

        position = self.position

        merkle = self.merkle

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txid": txid,
                "block_height": block_height,
                "position": position,
                "merkle": merkle,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        txid = d.pop("txid")

        block_height = d.pop("block_height")

        position = d.pop("position")

        merkle = cast(list[str], d.pop("merkle"))

        merkle_proof = cls(
            txid=txid,
            block_height=block_height,
            position=position,
            merkle=merkle,
        )

        merkle_proof.additional_properties = d
        return merkle_proof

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
