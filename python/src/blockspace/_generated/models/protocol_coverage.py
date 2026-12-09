from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProtocolCoverage")


@_attrs_define
class ProtocolCoverage:
    """
    Attributes:
        protocol (str):
        books (str):
        note (None | str):
        updated_at (datetime.datetime):
        tokens (int):
        first_height (int | None):
        last_height (int | None):
        a_bytes (float | None):
        c_bytes (float | None):
        ops (int):
    """

    protocol: str
    books: str
    note: None | str
    updated_at: datetime.datetime
    tokens: int
    first_height: int | None
    last_height: int | None
    a_bytes: float | None
    c_bytes: float | None
    ops: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        books = self.books

        note: None | str
        note = self.note

        updated_at = self.updated_at.isoformat()

        tokens = self.tokens

        first_height: int | None
        first_height = self.first_height

        last_height: int | None
        last_height = self.last_height

        a_bytes: float | None
        a_bytes = self.a_bytes

        c_bytes: float | None
        c_bytes = self.c_bytes

        ops = self.ops

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "books": books,
                "note": note,
                "updated_at": updated_at,
                "tokens": tokens,
                "first_height": first_height,
                "last_height": last_height,
                "a_bytes": a_bytes,
                "c_bytes": c_bytes,
                "ops": ops,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        books = d.pop("books")

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        tokens = d.pop("tokens")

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

        def _parse_a_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        a_bytes = _parse_a_bytes(d.pop("a_bytes"))

        def _parse_c_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        c_bytes = _parse_c_bytes(d.pop("c_bytes"))

        ops = d.pop("ops")

        protocol_coverage = cls(
            protocol=protocol,
            books=books,
            note=note,
            updated_at=updated_at,
            tokens=tokens,
            first_height=first_height,
            last_height=last_height,
            a_bytes=a_bytes,
            c_bytes=c_bytes,
            ops=ops,
        )

        protocol_coverage.additional_properties = d
        return protocol_coverage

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
