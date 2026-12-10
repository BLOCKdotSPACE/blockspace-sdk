from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PsbtInscriptionPlanTotals")


@_attrs_define
class PsbtInscriptionPlanTotals:
    """
    Attributes:
        required_sats (int):
        commit_fee_sats (int):
        reveal_fees_sats (int):
        postage_sats (int):
        change_sats (int):
        total_fee_sats (int): commit fee plus every reveal fee, as the engine computed it
    """

    required_sats: int
    commit_fee_sats: int
    reveal_fees_sats: int
    postage_sats: int
    change_sats: int
    total_fee_sats: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        required_sats = self.required_sats

        commit_fee_sats = self.commit_fee_sats

        reveal_fees_sats = self.reveal_fees_sats

        postage_sats = self.postage_sats

        change_sats = self.change_sats

        total_fee_sats = self.total_fee_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "required_sats": required_sats,
                "commit_fee_sats": commit_fee_sats,
                "reveal_fees_sats": reveal_fees_sats,
                "postage_sats": postage_sats,
                "change_sats": change_sats,
                "total_fee_sats": total_fee_sats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        required_sats = d.pop("required_sats")

        commit_fee_sats = d.pop("commit_fee_sats")

        reveal_fees_sats = d.pop("reveal_fees_sats")

        postage_sats = d.pop("postage_sats")

        change_sats = d.pop("change_sats")

        total_fee_sats = d.pop("total_fee_sats")

        psbt_inscription_plan_totals = cls(
            required_sats=required_sats,
            commit_fee_sats=commit_fee_sats,
            reveal_fees_sats=reveal_fees_sats,
            postage_sats=postage_sats,
            change_sats=change_sats,
            total_fee_sats=total_fee_sats,
        )

        psbt_inscription_plan_totals.additional_properties = d
        return psbt_inscription_plan_totals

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
