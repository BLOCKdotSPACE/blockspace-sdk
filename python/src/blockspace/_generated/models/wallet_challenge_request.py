from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.wallet_kind import WalletKind, check_wallet_kind

T = TypeVar("T", bound="WalletChallengeRequest")


@_attrs_define
class WalletChallengeRequest:
    """
    Attributes:
        kind (WalletKind):
        address (str): The address that will sign, on the path's network.
    """

    kind: WalletKind
    address: str

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        address = self.address

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "address": address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_wallet_kind(d.pop("kind"))

        address = d.pop("address")

        wallet_challenge_request = cls(
            kind=kind,
            address=address,
        )

        return wallet_challenge_request
