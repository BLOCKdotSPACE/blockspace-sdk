from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PsbtEstimateRevealsItem")


@_attrs_define
class PsbtEstimateRevealsItem:
    """
    Attributes:
        item_index (int):
        vsize (int):
        fee_sats (int):
        postage_sats (int):
        commit_output_sats (int): `fee_sats + postage_sats`: what the commit pays to this item.
    """

    item_index: int
    vsize: int
    fee_sats: int
    postage_sats: int
    commit_output_sats: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_index = self.item_index

        vsize = self.vsize

        fee_sats = self.fee_sats

        postage_sats = self.postage_sats

        commit_output_sats = self.commit_output_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item_index": item_index,
                "vsize": vsize,
                "fee_sats": fee_sats,
                "postage_sats": postage_sats,
                "commit_output_sats": commit_output_sats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        item_index = d.pop("item_index")

        vsize = d.pop("vsize")

        fee_sats = d.pop("fee_sats")

        postage_sats = d.pop("postage_sats")

        commit_output_sats = d.pop("commit_output_sats")

        psbt_estimate_reveals_item = cls(
            item_index=item_index,
            vsize=vsize,
            fee_sats=fee_sats,
            postage_sats=postage_sats,
            commit_output_sats=commit_output_sats,
        )

        psbt_estimate_reveals_item.additional_properties = d
        return psbt_estimate_reveals_item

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
