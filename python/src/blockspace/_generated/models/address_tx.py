from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddressTx")


@_attrs_define
class AddressTx:
    """
    Attributes:
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        height (int): Confirmation height; 0 or -1 when unconfirmed (-1: it has unconfirmed parents).
        fee_sats (int | None | Unset): Only for unconfirmed transactions.
    """

    txid: str
    height: int
    fee_sats: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        height = self.height

        fee_sats: int | None | Unset
        if isinstance(self.fee_sats, Unset):
            fee_sats = UNSET
        else:
            fee_sats = self.fee_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txid": txid,
                "height": height,
            }
        )
        if fee_sats is not UNSET:
            field_dict["fee_sats"] = fee_sats

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        txid = d.pop("txid")

        height = d.pop("height")

        def _parse_fee_sats(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee_sats = _parse_fee_sats(d.pop("fee_sats", UNSET))

        address_tx = cls(
            txid=txid,
            height=height,
            fee_sats=fee_sats,
        )

        address_tx.additional_properties = d
        return address_tx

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
