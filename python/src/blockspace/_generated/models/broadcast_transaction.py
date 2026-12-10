from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BroadcastTransaction")


@_attrs_define
class BroadcastTransaction:
    """Exactly one of `hex` or `psbt`.

    Attributes:
        hex_ (str | Unset): Lowercase hex bytes.
        psbt (str | Unset): A finalized PSBT, base64; the platform extracts the transaction.
    """

    hex_: str | Unset = UNSET
    psbt: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        hex_ = self.hex_

        psbt = self.psbt

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if hex_ is not UNSET:
            field_dict["hex"] = hex_
        if psbt is not UNSET:
            field_dict["psbt"] = psbt

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        hex_ = d.pop("hex", UNSET)

        psbt = d.pop("psbt", UNSET)

        broadcast_transaction = cls(
            hex_=hex_,
            psbt=psbt,
        )

        return broadcast_transaction
