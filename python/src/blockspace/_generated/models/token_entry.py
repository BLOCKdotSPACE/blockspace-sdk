from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenEntry")


@_attrs_define
class TokenEntry:
    """
    Attributes:
        token_id (int):
        protocol (str):
        ref (str):
        a_bytes (float):
        b_bytes (float):
        c_bytes (float):
        op (str | Unset): The operation, when the books record it per transaction (absent today).
        fees_sats (float | Unset): Attributed fee in sats; fractional, because a transaction's fee is shared among the
            tokens it touched.
    """

    token_id: int
    protocol: str
    ref: str
    a_bytes: float
    b_bytes: float
    c_bytes: float
    op: str | Unset = UNSET
    fees_sats: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_id = self.token_id

        protocol = self.protocol

        ref = self.ref

        a_bytes = self.a_bytes

        b_bytes = self.b_bytes

        c_bytes = self.c_bytes

        op = self.op

        fees_sats = self.fees_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token_id": token_id,
                "protocol": protocol,
                "ref": ref,
                "a_bytes": a_bytes,
                "b_bytes": b_bytes,
                "c_bytes": c_bytes,
            }
        )
        if op is not UNSET:
            field_dict["op"] = op
        if fees_sats is not UNSET:
            field_dict["fees_sats"] = fees_sats

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        token_id = d.pop("token_id")

        protocol = d.pop("protocol")

        ref = d.pop("ref")

        a_bytes = d.pop("a_bytes")

        b_bytes = d.pop("b_bytes")

        c_bytes = d.pop("c_bytes")

        op = d.pop("op", UNSET)

        fees_sats = d.pop("fees_sats", UNSET)

        token_entry = cls(
            token_id=token_id,
            protocol=protocol,
            ref=ref,
            a_bytes=a_bytes,
            b_bytes=b_bytes,
            c_bytes=c_bytes,
            op=op,
            fees_sats=fees_sats,
        )

        token_entry.additional_properties = d
        return token_entry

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
