from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BatchDetailPaymentsItem")


@_attrs_define
class BatchDetailPaymentsItem:
    """
    Attributes:
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        vout (int):
        value_sats (int):
        block_height (int | None):
        observed_at (datetime.datetime):
        confirmed_at (datetime.datetime | None | Unset):
    """

    txid: str
    vout: int
    value_sats: int
    block_height: int | None
    observed_at: datetime.datetime
    confirmed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        vout = self.vout

        value_sats = self.value_sats

        block_height: int | None
        block_height = self.block_height

        observed_at = self.observed_at.isoformat()

        confirmed_at: None | str | Unset
        if isinstance(self.confirmed_at, Unset):
            confirmed_at = UNSET
        elif isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txid": txid,
                "vout": vout,
                "value_sats": value_sats,
                "block_height": block_height,
                "observed_at": observed_at,
            }
        )
        if confirmed_at is not UNSET:
            field_dict["confirmed_at"] = confirmed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        txid = d.pop("txid")

        vout = d.pop("vout")

        value_sats = d.pop("value_sats")

        def _parse_block_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        block_height = _parse_block_height(d.pop("block_height"))

        observed_at = datetime.datetime.fromisoformat(d.pop("observed_at"))

        def _parse_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)

                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmed_at", UNSET))

        batch_detail_payments_item = cls(
            txid=txid,
            vout=vout,
            value_sats=value_sats,
            block_height=block_height,
            observed_at=observed_at,
            confirmed_at=confirmed_at,
        )

        batch_detail_payments_item.additional_properties = d
        return batch_detail_payments_item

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
