from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Utxo")


@_attrs_define
class Utxo:
    """
    Attributes:
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        vout (int):
        value_sats (int):
        height (int): Confirmation height; 0 when unconfirmed.
    """

    txid: str
    vout: int
    value_sats: int
    height: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        vout = self.vout

        value_sats = self.value_sats

        height = self.height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txid": txid,
                "vout": vout,
                "value_sats": value_sats,
                "height": height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        txid = d.pop("txid")

        vout = d.pop("vout")

        value_sats = d.pop("value_sats")

        height = d.pop("height")

        utxo = cls(
            txid=txid,
            vout=vout,
            value_sats=value_sats,
            height=height,
        )

        utxo.additional_properties = d
        return utxo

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
