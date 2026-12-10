from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.inscribe_user_identity_provider import (
    InscribeUserIdentityProvider,
    check_inscribe_user_identity_provider,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InscribeUser")


@_attrs_define
class InscribeUser:
    """
    Attributes:
        id (str):
        identity_provider (InscribeUserIdentityProvider):
        display_name (None | str):
        email (None | str | Unset):
        addresses (list[str] | Unset): Linked wallet addresses.
    """

    id: str
    identity_provider: InscribeUserIdentityProvider
    display_name: None | str
    email: None | str | Unset = UNSET
    addresses: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        identity_provider: str = self.identity_provider

        display_name: None | str
        display_name = self.display_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        addresses: list[str] | Unset = UNSET
        if not isinstance(self.addresses, Unset):
            addresses = self.addresses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "identity_provider": identity_provider,
                "display_name": display_name,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if addresses is not UNSET:
            field_dict["addresses"] = addresses

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        identity_provider = check_inscribe_user_identity_provider(
            d.pop("identity_provider")
        )

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        addresses = cast(list[str], d.pop("addresses", UNSET))

        inscribe_user = cls(
            id=id,
            identity_provider=identity_provider,
            display_name=display_name,
            email=email,
            addresses=addresses,
        )

        inscribe_user.additional_properties = d
        return inscribe_user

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
