from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="FundingKeyOrigin")


@_attrs_define
class FundingKeyOrigin:
    """Where a funding input's key comes from. Written into PSBT_IN_TAP_BIP32_DERIVATION (empty leaf-hash list) for a P2TR
    input and PSBT_IN_BIP32_DERIVATION otherwise; both are keyed by `public_key`.

        Attributes:
            master_fingerprint (str):
            path (str):
            public_key (str): The key at that path, x-only for P2TR and compressed for the others.
    """

    master_fingerprint: str
    path: str
    public_key: str

    def to_dict(self) -> dict[str, Any]:
        master_fingerprint = self.master_fingerprint

        path = self.path

        public_key = self.public_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "master_fingerprint": master_fingerprint,
                "path": path,
                "public_key": public_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        master_fingerprint = d.pop("master_fingerprint")

        path = d.pop("path")

        public_key = d.pop("public_key")

        funding_key_origin = cls(
            master_fingerprint=master_fingerprint,
            path=path,
            public_key=public_key,
        )

        return funding_key_origin
