from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CommitOutput")


@_attrs_define
class CommitOutput:
    """
    Attributes:
        vout (int):
        value_sats (int):
        address (str):
        item_index (int | None): The item this output funds; null for change.
    """

    vout: int
    value_sats: int
    address: str
    item_index: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vout = self.vout

        value_sats = self.value_sats

        address = self.address

        item_index: int | None
        item_index = self.item_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vout": vout,
                "value_sats": value_sats,
                "address": address,
                "item_index": item_index,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vout = d.pop("vout")

        value_sats = d.pop("value_sats")

        address = d.pop("address")

        def _parse_item_index(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        item_index = _parse_item_index(d.pop("item_index"))

        commit_output = cls(
            vout=vout,
            value_sats=value_sats,
            address=address,
            item_index=item_index,
        )

        commit_output.additional_properties = d
        return commit_output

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
