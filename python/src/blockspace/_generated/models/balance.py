from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Balance")


@_attrs_define
class Balance:
    """
    Attributes:
        protocol (str):
        asset_id (str):
        source (str):
        address (str):
        balance (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide by
            10^decimals to display.
        block_height (int): Height of the last change to this balance.
    """

    protocol: str
    asset_id: str
    source: str
    address: str
    balance: str
    block_height: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        asset_id = self.asset_id

        source = self.source

        address = self.address

        balance = self.balance

        block_height = self.block_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "asset_id": asset_id,
                "source": source,
                "address": address,
                "balance": balance,
                "block_height": block_height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        asset_id = d.pop("asset_id")

        source = d.pop("source")

        address = d.pop("address")

        balance = d.pop("balance")

        block_height = d.pop("block_height")

        balance = cls(
            protocol=protocol,
            asset_id=asset_id,
            source=source,
            address=address,
            balance=balance,
            block_height=block_height,
        )

        balance.additional_properties = d
        return balance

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
