from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProtocolSource")


@_attrs_define
class ProtocolSource:
    """
    Attributes:
        claim_source (str):
        tokens (int):
        entries (int):
        a_bytes (float):
        b_bytes (float):
        c_bytes (float):
        a_fees_sats (float): Attributed fee in sats; fractional, because a transaction's fee is shared among the tokens
            it touched.
        a_vbytes (float | Unset):
        b_vbytes (float | Unset):
        c_vbytes (float | Unset):
    """

    claim_source: str
    tokens: int
    entries: int
    a_bytes: float
    b_bytes: float
    c_bytes: float
    a_fees_sats: float
    a_vbytes: float | Unset = UNSET
    b_vbytes: float | Unset = UNSET
    c_vbytes: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        claim_source = self.claim_source

        tokens = self.tokens

        entries = self.entries

        a_bytes = self.a_bytes

        b_bytes = self.b_bytes

        c_bytes = self.c_bytes

        a_fees_sats = self.a_fees_sats

        a_vbytes = self.a_vbytes

        b_vbytes = self.b_vbytes

        c_vbytes = self.c_vbytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "claim_source": claim_source,
                "tokens": tokens,
                "entries": entries,
                "a_bytes": a_bytes,
                "b_bytes": b_bytes,
                "c_bytes": c_bytes,
                "a_fees_sats": a_fees_sats,
            }
        )
        if a_vbytes is not UNSET:
            field_dict["a_vbytes"] = a_vbytes
        if b_vbytes is not UNSET:
            field_dict["b_vbytes"] = b_vbytes
        if c_vbytes is not UNSET:
            field_dict["c_vbytes"] = c_vbytes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        claim_source = d.pop("claim_source")

        tokens = d.pop("tokens")

        entries = d.pop("entries")

        a_bytes = d.pop("a_bytes")

        b_bytes = d.pop("b_bytes")

        c_bytes = d.pop("c_bytes")

        a_fees_sats = d.pop("a_fees_sats")

        a_vbytes = d.pop("a_vbytes", UNSET)

        b_vbytes = d.pop("b_vbytes", UNSET)

        c_vbytes = d.pop("c_vbytes", UNSET)

        protocol_source = cls(
            claim_source=claim_source,
            tokens=tokens,
            entries=entries,
            a_bytes=a_bytes,
            b_bytes=b_bytes,
            c_bytes=c_bytes,
            a_fees_sats=a_fees_sats,
            a_vbytes=a_vbytes,
            b_vbytes=b_vbytes,
            c_vbytes=c_vbytes,
        )

        protocol_source.additional_properties = d
        return protocol_source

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
