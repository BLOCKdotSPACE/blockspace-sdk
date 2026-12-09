from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressHolding")


@_attrs_define
class AddressHolding:
    """
    Attributes:
        token_id (int):
        protocol (str):
        ref (str):
        attributed (float | None):
        name (None | str | Unset):
        balance (None | str | Unset):
    """

    token_id: int
    protocol: str
    ref: str
    attributed: float | None
    name: None | str | Unset = UNSET
    balance: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_id = self.token_id

        protocol = self.protocol

        ref = self.ref

        attributed: float | None
        attributed = self.attributed

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        balance: None | str | Unset
        if isinstance(self.balance, Unset):
            balance = UNSET
        else:
            balance = self.balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token_id": token_id,
                "protocol": protocol,
                "ref": ref,
                "attributed": attributed,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        token_id = d.pop("token_id")

        protocol = d.pop("protocol")

        ref = d.pop("ref")

        def _parse_attributed(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        attributed = _parse_attributed(d.pop("attributed"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        balance = _parse_balance(d.pop("balance", UNSET))

        address_holding = cls(
            token_id=token_id,
            protocol=protocol,
            ref=ref,
            attributed=attributed,
            name=name,
            balance=balance,
        )

        address_holding.additional_properties = d
        return address_holding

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
