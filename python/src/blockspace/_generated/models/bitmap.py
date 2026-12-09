from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Bitmap")


@_attrs_define
class Bitmap:
    """
    Attributes:
        bitmap_number (int):
        name (str):
        inscription_id (str):
        inscription_number (int):
        block_height (int):
        owner_address (None | str):
        owner_since_height (int | None):
    """

    bitmap_number: int
    name: str
    inscription_id: str
    inscription_number: int
    block_height: int
    owner_address: None | str
    owner_since_height: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bitmap_number = self.bitmap_number

        name = self.name

        inscription_id = self.inscription_id

        inscription_number = self.inscription_number

        block_height = self.block_height

        owner_address: None | str
        owner_address = self.owner_address

        owner_since_height: int | None
        owner_since_height = self.owner_since_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bitmap_number": bitmap_number,
                "name": name,
                "inscription_id": inscription_id,
                "inscription_number": inscription_number,
                "block_height": block_height,
                "owner_address": owner_address,
                "owner_since_height": owner_since_height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bitmap_number = d.pop("bitmap_number")

        name = d.pop("name")

        inscription_id = d.pop("inscription_id")

        inscription_number = d.pop("inscription_number")

        block_height = d.pop("block_height")

        def _parse_owner_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_address = _parse_owner_address(d.pop("owner_address"))

        def _parse_owner_since_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        owner_since_height = _parse_owner_since_height(d.pop("owner_since_height"))

        bitmap = cls(
            bitmap_number=bitmap_number,
            name=name,
            inscription_id=inscription_id,
            inscription_number=inscription_number,
            block_height=block_height,
            owner_address=owner_address,
            owner_since_height=owner_since_height,
        )

        bitmap.additional_properties = d
        return bitmap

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
