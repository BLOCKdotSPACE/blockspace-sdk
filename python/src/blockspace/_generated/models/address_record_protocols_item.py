from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddressRecordProtocolsItem")


@_attrs_define
class AddressRecordProtocolsItem:
    """
    Attributes:
        protocol (str):
        tokens (int):
        content_bytes (float):
        structure_bytes (float):
        overhead_bytes (float):
    """

    protocol: str
    tokens: int
    content_bytes: float
    structure_bytes: float
    overhead_bytes: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        tokens = self.tokens

        content_bytes = self.content_bytes

        structure_bytes = self.structure_bytes

        overhead_bytes = self.overhead_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "tokens": tokens,
                "content_bytes": content_bytes,
                "structure_bytes": structure_bytes,
                "overhead_bytes": overhead_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        tokens = d.pop("tokens")

        content_bytes = d.pop("content_bytes")

        structure_bytes = d.pop("structure_bytes")

        overhead_bytes = d.pop("overhead_bytes")

        address_record_protocols_item = cls(
            protocol=protocol,
            tokens=tokens,
            content_bytes=content_bytes,
            structure_bytes=structure_bytes,
            overhead_bytes=overhead_bytes,
        )

        address_record_protocols_item.additional_properties = d
        return address_record_protocols_item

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
