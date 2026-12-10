from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TokenAlias")


@_attrs_define
class TokenAlias:
    """
    Attributes:
        label_type (str):
        label (str):
        provenance (str):
        token_id (int):
        protocol (str):
        ref (str):
    """

    label_type: str
    label: str
    provenance: str
    token_id: int
    protocol: str
    ref: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label_type = self.label_type

        label = self.label

        provenance = self.provenance

        token_id = self.token_id

        protocol = self.protocol

        ref = self.ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "label_type": label_type,
                "label": label,
                "provenance": provenance,
                "token_id": token_id,
                "protocol": protocol,
                "ref": ref,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        label_type = d.pop("label_type")

        label = d.pop("label")

        provenance = d.pop("provenance")

        token_id = d.pop("token_id")

        protocol = d.pop("protocol")

        ref = d.pop("ref")

        token_alias = cls(
            label_type=label_type,
            label=label,
            provenance=provenance,
            token_id=token_id,
            protocol=protocol,
            ref=ref,
        )

        token_alias.additional_properties = d
        return token_alias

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
