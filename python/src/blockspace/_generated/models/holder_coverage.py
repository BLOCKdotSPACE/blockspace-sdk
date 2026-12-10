from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HolderCoverage")


@_attrs_define
class HolderCoverage:
    """
    Attributes:
        protocol (str):
        placed_bytes (float):
        total_bytes (float):
        share (float): 0 to 1.
        holders_height (int | None | Unset):
    """

    protocol: str
    placed_bytes: float
    total_bytes: float
    share: float
    holders_height: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        placed_bytes = self.placed_bytes

        total_bytes = self.total_bytes

        share = self.share

        holders_height: int | None | Unset
        if isinstance(self.holders_height, Unset):
            holders_height = UNSET
        else:
            holders_height = self.holders_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "placed_bytes": placed_bytes,
                "total_bytes": total_bytes,
                "share": share,
            }
        )
        if holders_height is not UNSET:
            field_dict["holders_height"] = holders_height

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        placed_bytes = d.pop("placed_bytes")

        total_bytes = d.pop("total_bytes")

        share = d.pop("share")

        def _parse_holders_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        holders_height = _parse_holders_height(d.pop("holders_height", UNSET))

        holder_coverage = cls(
            protocol=protocol,
            placed_bytes=placed_bytes,
            total_bytes=total_bytes,
            share=share,
            holders_height=holders_height,
        )

        holder_coverage.additional_properties = d
        return holder_coverage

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
