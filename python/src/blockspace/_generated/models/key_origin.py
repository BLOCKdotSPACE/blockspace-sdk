from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="KeyOrigin")


@_attrs_define
class KeyOrigin:
    """Where `reveal_public_key` comes from in the signer's HD wallet. Written into the reveal PSBTs'
    PSBT_IN_TAP_BIP32_DERIVATION, which hardware and HD wallets need to find the key.

        Attributes:
            master_fingerprint (str):
            path (str): e.g. `m/86'/0'/0'/0/5`
    """

    master_fingerprint: str
    path: str

    def to_dict(self) -> dict[str, Any]:
        master_fingerprint = self.master_fingerprint

        path = self.path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "master_fingerprint": master_fingerprint,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        master_fingerprint = d.pop("master_fingerprint")

        path = d.pop("path")

        key_origin = cls(
            master_fingerprint=master_fingerprint,
            path=path,
        )

        return key_origin
