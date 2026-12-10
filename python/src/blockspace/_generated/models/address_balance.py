from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddressBalance")


@_attrs_define
class AddressBalance:
    """
    Attributes:
        address (str):
        confirmed_sats (int):
        unconfirmed_sats (int): Net mempool change; may be negative.
    """

    address: str
    confirmed_sats: int
    unconfirmed_sats: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        confirmed_sats = self.confirmed_sats

        unconfirmed_sats = self.unconfirmed_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "confirmed_sats": confirmed_sats,
                "unconfirmed_sats": unconfirmed_sats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        address = d.pop("address")

        confirmed_sats = d.pop("confirmed_sats")

        unconfirmed_sats = d.pop("unconfirmed_sats")

        address_balance = cls(
            address=address,
            confirmed_sats=confirmed_sats,
            unconfirmed_sats=unconfirmed_sats,
        )

        address_balance.additional_properties = d
        return address_balance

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
