from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ResidueTransaction")


@_attrs_define
class ResidueTransaction:
    """
    Attributes:
        height (int):
        tx_index (int):
        size (int):
        sites (str): Where the unexplained bytes are, e.g. `wit0`, `out0.spk`.
        unexplained_base (int):
        unexplained_witness (int):
        unexplained (int):
    """

    height: int
    tx_index: int
    size: int
    sites: str
    unexplained_base: int
    unexplained_witness: int
    unexplained: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        tx_index = self.tx_index

        size = self.size

        sites = self.sites

        unexplained_base = self.unexplained_base

        unexplained_witness = self.unexplained_witness

        unexplained = self.unexplained

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "tx_index": tx_index,
                "size": size,
                "sites": sites,
                "unexplained_base": unexplained_base,
                "unexplained_witness": unexplained_witness,
                "unexplained": unexplained,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        height = d.pop("height")

        tx_index = d.pop("tx_index")

        size = d.pop("size")

        sites = d.pop("sites")

        unexplained_base = d.pop("unexplained_base")

        unexplained_witness = d.pop("unexplained_witness")

        unexplained = d.pop("unexplained")

        residue_transaction = cls(
            height=height,
            tx_index=tx_index,
            size=size,
            sites=sites,
            unexplained_base=unexplained_base,
            unexplained_witness=unexplained_witness,
            unexplained=unexplained,
        )

        residue_transaction.additional_properties = d
        return residue_transaction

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
