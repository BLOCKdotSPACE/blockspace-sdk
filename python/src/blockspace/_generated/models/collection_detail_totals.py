from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CollectionDetailTotals")


@_attrs_define
class CollectionDetailTotals:
    """
    Attributes:
        a_bytes (float):
        b_bytes (float):
        c_bytes (float):
        first_height (int | None):
        last_height (int | None):
    """

    a_bytes: float
    b_bytes: float
    c_bytes: float
    first_height: int | None
    last_height: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        a_bytes = self.a_bytes

        b_bytes = self.b_bytes

        c_bytes = self.c_bytes

        first_height: int | None
        first_height = self.first_height

        last_height: int | None
        last_height = self.last_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "a_bytes": a_bytes,
                "b_bytes": b_bytes,
                "c_bytes": c_bytes,
                "first_height": first_height,
                "last_height": last_height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        a_bytes = d.pop("a_bytes")

        b_bytes = d.pop("b_bytes")

        c_bytes = d.pop("c_bytes")

        def _parse_first_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        first_height = _parse_first_height(d.pop("first_height"))

        def _parse_last_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_height = _parse_last_height(d.pop("last_height"))

        collection_detail_totals = cls(
            a_bytes=a_bytes,
            b_bytes=b_bytes,
            c_bytes=c_bytes,
            first_height=first_height,
            last_height=last_height,
        )

        collection_detail_totals.additional_properties = d
        return collection_detail_totals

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
