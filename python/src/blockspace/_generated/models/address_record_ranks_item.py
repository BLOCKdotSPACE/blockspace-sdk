from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddressRecordRanksItem")


@_attrs_define
class AddressRecordRanksItem:
    """
    Attributes:
        book (str):
        denom (str):
        protocol (None | str):
        rank (int):
    """

    book: str
    denom: str
    protocol: None | str
    rank: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        book = self.book

        denom = self.denom

        protocol: None | str
        protocol = self.protocol

        rank = self.rank

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "book": book,
                "denom": denom,
                "protocol": protocol,
                "rank": rank,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        book = d.pop("book")

        denom = d.pop("denom")

        def _parse_protocol(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        protocol = _parse_protocol(d.pop("protocol"))

        rank = d.pop("rank")

        address_record_ranks_item = cls(
            book=book,
            denom=denom,
            protocol=protocol,
            rank=rank,
        )

        address_record_ranks_item.additional_properties = d
        return address_record_ranks_item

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
