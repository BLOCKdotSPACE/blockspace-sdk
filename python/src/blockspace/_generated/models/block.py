from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Block")


@_attrs_define
class Block:
    """
    Attributes:
        height (int):
        hash_ (str):
        parent_hash (str):
        seen_at (datetime.datetime): When chain-db first recorded the block.
    """

    height: int
    hash_: str
    parent_hash: str
    seen_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        hash_ = self.hash_

        parent_hash = self.parent_hash

        seen_at = self.seen_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "hash": hash_,
                "parent_hash": parent_hash,
                "seen_at": seen_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        height = d.pop("height")

        hash_ = d.pop("hash")

        parent_hash = d.pop("parent_hash")

        seen_at = datetime.datetime.fromisoformat(d.pop("seen_at"))

        block = cls(
            height=height,
            hash_=hash_,
            parent_hash=parent_hash,
            seen_at=seen_at,
        )

        block.additional_properties = d
        return block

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
