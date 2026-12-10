from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WalletVerifyRequest")


@_attrs_define
class WalletVerifyRequest:
    """
    Attributes:
        challenge_id (UUID):
        address (str):
        signature (str): BIP-322 simple signature over `message`, base64.
    """

    challenge_id: UUID
    address: str
    signature: str

    def to_dict(self) -> dict[str, Any]:
        challenge_id = str(self.challenge_id)

        address = self.address

        signature = self.signature

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "challenge_id": challenge_id,
                "address": address,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        challenge_id = UUID(d.pop("challenge_id"))

        address = d.pop("address")

        signature = d.pop("signature")

        wallet_verify_request = cls(
            challenge_id=challenge_id,
            address=address,
            signature=signature,
        )

        return wallet_verify_request
