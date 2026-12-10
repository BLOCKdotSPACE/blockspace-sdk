from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RuneHolder")


@_attrs_define
class RuneHolder:
    """
    Attributes:
        address (str):
        balance (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide by
            10^decimals to display.
        total_operations (int):
        block_height (int):
    """

    address: str
    balance: str
    total_operations: int
    block_height: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        balance = self.balance

        total_operations = self.total_operations

        block_height = self.block_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "balance": balance,
                "total_operations": total_operations,
                "block_height": block_height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        address = d.pop("address")

        balance = d.pop("balance")

        total_operations = d.pop("total_operations")

        block_height = d.pop("block_height")

        rune_holder = cls(
            address=address,
            balance=balance,
            total_operations=total_operations,
            block_height=block_height,
        )

        rune_holder.additional_properties = d
        return rune_holder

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
