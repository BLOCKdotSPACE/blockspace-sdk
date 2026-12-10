from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.protocol_totals_families_item import ProtocolTotalsFamiliesItem


T = TypeVar("T", bound="ProtocolTotals")


@_attrs_define
class ProtocolTotals:
    """
    Attributes:
        protocol (str):
        label (str):
        books (str): Which books measure it, e.g. `ABC`.
        book_measured (bool):
        tokens (int):
        attributed (float | None): Bytes in the chosen book and unit.
        a_bytes (float | None):
        c_bytes (float | None):
        fees_sats (float | None): Attributed fee in sats; fractional, because a transaction's fee is shared among the
            tokens it touched.
        ops (int):
        first_height (int | None):
        last_height (int | None):
        families (list[ProtocolTotalsFamiliesItem] | Unset): Sub-items of the family, if any.
    """

    protocol: str
    label: str
    books: str
    book_measured: bool
    tokens: int
    attributed: float | None
    a_bytes: float | None
    c_bytes: float | None
    fees_sats: float | None
    ops: int
    first_height: int | None
    last_height: int | None
    families: list[ProtocolTotalsFamiliesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        label = self.label

        books = self.books

        book_measured = self.book_measured

        tokens = self.tokens

        attributed: float | None
        attributed = self.attributed

        a_bytes: float | None
        a_bytes = self.a_bytes

        c_bytes: float | None
        c_bytes = self.c_bytes

        fees_sats: float | None
        fees_sats = self.fees_sats

        ops = self.ops

        first_height: int | None
        first_height = self.first_height

        last_height: int | None
        last_height = self.last_height

        families: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.families, Unset):
            families = []
            for families_item_data in self.families:
                families_item = families_item_data.to_dict()
                families.append(families_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "label": label,
                "books": books,
                "book_measured": book_measured,
                "tokens": tokens,
                "attributed": attributed,
                "a_bytes": a_bytes,
                "c_bytes": c_bytes,
                "fees_sats": fees_sats,
                "ops": ops,
                "first_height": first_height,
                "last_height": last_height,
            }
        )
        if families is not UNSET:
            field_dict["families"] = families

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.protocol_totals_families_item import ProtocolTotalsFamiliesItem

        d = dict(src_dict)
        protocol = d.pop("protocol")

        label = d.pop("label")

        books = d.pop("books")

        book_measured = d.pop("book_measured")

        tokens = d.pop("tokens")

        def _parse_attributed(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        attributed = _parse_attributed(d.pop("attributed"))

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

        def _parse_fees_sats(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        fees_sats = _parse_fees_sats(d.pop("fees_sats"))

        ops = d.pop("ops")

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

        _families = d.pop("families", UNSET)
        families: list[ProtocolTotalsFamiliesItem] | Unset = UNSET
        if _families is not UNSET:
            families = []
            for families_item_data in _families:
                families_item = ProtocolTotalsFamiliesItem.from_dict(families_item_data)

                families.append(families_item)

        protocol_totals = cls(
            protocol=protocol,
            label=label,
            books=books,
            book_measured=book_measured,
            tokens=tokens,
            attributed=attributed,
            a_bytes=a_bytes,
            c_bytes=c_bytes,
            fees_sats=fees_sats,
            ops=ops,
            first_height=first_height,
            last_height=last_height,
            families=families,
        )

        protocol_totals.additional_properties = d
        return protocol_totals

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
