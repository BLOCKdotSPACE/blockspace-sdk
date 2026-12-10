from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProtocolTotalsFamiliesItem")


@_attrs_define
class ProtocolTotalsFamiliesItem:
    """
    Attributes:
        sub (str):
        attributed (float | None):
    """

    sub: str
    attributed: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub = self.sub

        attributed: float | None
        attributed = self.attributed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sub": sub,
                "attributed": attributed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sub = d.pop("sub")

        def _parse_attributed(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        attributed = _parse_attributed(d.pop("attributed"))

        protocol_totals_families_item = cls(
            sub=sub,
            attributed=attributed,
        )

        protocol_totals_families_item.additional_properties = d
        return protocol_totals_families_item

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
