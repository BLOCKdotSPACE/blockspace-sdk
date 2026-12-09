from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProtocolBytes")


@_attrs_define
class ProtocolBytes:
    """
    Attributes:
        protocol (str):
        a_bytes (float):
        b_bytes (float):
        c_bytes (float):
        fees_sats (float): Attributed fee in sats; fractional, because a transaction's fee is shared among the tokens it
            touched.
        a_vbytes (float | Unset):
    """

    protocol: str
    a_bytes: float
    b_bytes: float
    c_bytes: float
    fees_sats: float
    a_vbytes: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        a_bytes = self.a_bytes

        b_bytes = self.b_bytes

        c_bytes = self.c_bytes

        fees_sats = self.fees_sats

        a_vbytes = self.a_vbytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "a_bytes": a_bytes,
                "b_bytes": b_bytes,
                "c_bytes": c_bytes,
                "fees_sats": fees_sats,
            }
        )
        if a_vbytes is not UNSET:
            field_dict["a_vbytes"] = a_vbytes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        a_bytes = d.pop("a_bytes")

        b_bytes = d.pop("b_bytes")

        c_bytes = d.pop("c_bytes")

        fees_sats = d.pop("fees_sats")

        a_vbytes = d.pop("a_vbytes", UNSET)

        protocol_bytes = cls(
            protocol=protocol,
            a_bytes=a_bytes,
            b_bytes=b_bytes,
            c_bytes=c_bytes,
            fees_sats=fees_sats,
            a_vbytes=a_vbytes,
        )

        protocol_bytes.additional_properties = d
        return protocol_bytes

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
