from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.test_network import TestNetwork, check_test_network
from ..models.wallet_verified_identity_provider import (
    WalletVerifiedIdentityProvider,
    check_wallet_verified_identity_provider,
)
from ..models.wallet_verified_token_type_type_1 import (
    WalletVerifiedTokenTypeType1,
    check_wallet_verified_token_type_type_1,
)
from ..models.wallet_verified_token_type_type_2_type_1 import (
    WalletVerifiedTokenTypeType2Type1,
    check_wallet_verified_token_type_type_2_type_1,
)
from ..models.wallet_verified_token_type_type_3_type_1 import (
    WalletVerifiedTokenTypeType3Type1,
    check_wallet_verified_token_type_type_3_type_1,
)

T = TypeVar("T", bound="WalletVerified")


@_attrs_define
class WalletVerified:
    """
    Attributes:
        user_id (str):
        identity_provider (WalletVerifiedIdentityProvider):
        address (str):
        network (TestNetwork): A Bitcoin test network.
        linked_at (datetime.datetime):
        token (None | str): The wallet token to send as `Authorization: Bearer` (`UserToken`). Null when the address was
            linked to an Authentik user.
        token_type (None | WalletVerifiedTokenTypeType1 | WalletVerifiedTokenTypeType2Type1 |
            WalletVerifiedTokenTypeType3Type1):
        expires_at (datetime.datetime | None):
    """

    user_id: str
    identity_provider: WalletVerifiedIdentityProvider
    address: str
    network: TestNetwork
    linked_at: datetime.datetime
    token: None | str
    token_type: (
        None
        | WalletVerifiedTokenTypeType1
        | WalletVerifiedTokenTypeType2Type1
        | WalletVerifiedTokenTypeType3Type1
    )
    expires_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        identity_provider: str = self.identity_provider

        address = self.address

        network: str = self.network

        linked_at = self.linked_at.isoformat()

        token: None | str
        token = self.token

        token_type: None | str
        if (
            isinstance(self.token_type, str)
            or isinstance(self.token_type, str)
            or isinstance(self.token_type, str)
        ):
            token_type = self.token_type
        else:
            token_type = self.token_type

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
                "identity_provider": identity_provider,
                "address": address,
                "network": network,
                "linked_at": linked_at,
                "token": token,
                "token_type": token_type,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        user_id = d.pop("user_id")

        identity_provider = check_wallet_verified_identity_provider(
            d.pop("identity_provider")
        )

        address = d.pop("address")

        network = check_test_network(d.pop("network"))

        linked_at = datetime.datetime.fromisoformat(d.pop("linked_at"))

        def _parse_token(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        token = _parse_token(d.pop("token"))

        def _parse_token_type(
            data: object,
        ) -> (
            None
            | WalletVerifiedTokenTypeType1
            | WalletVerifiedTokenTypeType2Type1
            | WalletVerifiedTokenTypeType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_type_type_1 = check_wallet_verified_token_type_type_1(data)

                return token_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_type_type_2_type_1 = (
                    check_wallet_verified_token_type_type_2_type_1(data)
                )

                return token_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_type_type_3_type_1 = (
                    check_wallet_verified_token_type_type_3_type_1(data)
                )

                return token_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | WalletVerifiedTokenTypeType1
                | WalletVerifiedTokenTypeType2Type1
                | WalletVerifiedTokenTypeType3Type1,
                data,
            )

        token_type = _parse_token_type(d.pop("token_type"))

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        wallet_verified = cls(
            user_id=user_id,
            identity_provider=identity_provider,
            address=address,
            network=network,
            linked_at=linked_at,
            token=token,
            token_type=token_type,
            expires_at=expires_at,
        )

        wallet_verified.additional_properties = d
        return wallet_verified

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
