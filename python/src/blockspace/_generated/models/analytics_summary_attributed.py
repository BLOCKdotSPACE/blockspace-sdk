from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalyticsSummaryAttributed")


@_attrs_define
class AnalyticsSummaryAttributed:
    """
    Attributes:
        chain_bytes (int):
        a_bytes (float):
        b_bytes (float):
        c_bytes (float):
        blocks_touched (int):
    """

    chain_bytes: int
    a_bytes: float
    b_bytes: float
    c_bytes: float
    blocks_touched: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chain_bytes = self.chain_bytes

        a_bytes = self.a_bytes

        b_bytes = self.b_bytes

        c_bytes = self.c_bytes

        blocks_touched = self.blocks_touched

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chain_bytes": chain_bytes,
                "a_bytes": a_bytes,
                "b_bytes": b_bytes,
                "c_bytes": c_bytes,
                "blocks_touched": blocks_touched,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        chain_bytes = d.pop("chain_bytes")

        a_bytes = d.pop("a_bytes")

        b_bytes = d.pop("b_bytes")

        c_bytes = d.pop("c_bytes")

        blocks_touched = d.pop("blocks_touched")

        analytics_summary_attributed = cls(
            chain_bytes=chain_bytes,
            a_bytes=a_bytes,
            b_bytes=b_bytes,
            c_bytes=c_bytes,
            blocks_touched=blocks_touched,
        )

        analytics_summary_attributed.additional_properties = d
        return analytics_summary_attributed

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
