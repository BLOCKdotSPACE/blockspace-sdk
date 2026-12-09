from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BatchItem")


@_attrs_define
class BatchItem:
    """
    Attributes:
        index (int):
        recipient_address (str):
        reveal_address (str):
        required_sats (int):
        reveal_txid (None | str):
        confirmed_at (datetime.datetime | None):
        inscription_id (None | str):
        reveal_broadcast_at (datetime.datetime | None | Unset):
    """

    index: int
    recipient_address: str
    reveal_address: str
    required_sats: int
    reveal_txid: None | str
    confirmed_at: datetime.datetime | None
    inscription_id: None | str
    reveal_broadcast_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        recipient_address = self.recipient_address

        reveal_address = self.reveal_address

        required_sats = self.required_sats

        reveal_txid: None | str
        reveal_txid = self.reveal_txid

        confirmed_at: None | str
        if isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        inscription_id: None | str
        inscription_id = self.inscription_id

        reveal_broadcast_at: None | str | Unset
        if isinstance(self.reveal_broadcast_at, Unset):
            reveal_broadcast_at = UNSET
        elif isinstance(self.reveal_broadcast_at, datetime.datetime):
            reveal_broadcast_at = self.reveal_broadcast_at.isoformat()
        else:
            reveal_broadcast_at = self.reveal_broadcast_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "recipient_address": recipient_address,
                "reveal_address": reveal_address,
                "required_sats": required_sats,
                "reveal_txid": reveal_txid,
                "confirmed_at": confirmed_at,
                "inscription_id": inscription_id,
            }
        )
        if reveal_broadcast_at is not UNSET:
            field_dict["reveal_broadcast_at"] = reveal_broadcast_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        index = d.pop("index")

        recipient_address = d.pop("recipient_address")

        reveal_address = d.pop("reveal_address")

        required_sats = d.pop("required_sats")

        def _parse_reveal_txid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reveal_txid = _parse_reveal_txid(d.pop("reveal_txid"))

        def _parse_confirmed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)

                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmed_at"))

        def _parse_inscription_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        inscription_id = _parse_inscription_id(d.pop("inscription_id"))

        def _parse_reveal_broadcast_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reveal_broadcast_at_type_0 = datetime.datetime.fromisoformat(data)

                return reveal_broadcast_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        reveal_broadcast_at = _parse_reveal_broadcast_at(
            d.pop("reveal_broadcast_at", UNSET)
        )

        batch_item = cls(
            index=index,
            recipient_address=recipient_address,
            reveal_address=reveal_address,
            required_sats=required_sats,
            reveal_txid=reveal_txid,
            confirmed_at=confirmed_at,
            inscription_id=inscription_id,
            reveal_broadcast_at=reveal_broadcast_at,
        )

        batch_item.additional_properties = d
        return batch_item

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
