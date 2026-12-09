from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.broadcast_result_results_item_status import (
    BroadcastResultResultsItemStatus,
    check_broadcast_result_results_item_status,
)

T = TypeVar("T", bound="BroadcastResultResultsItem")


@_attrs_define
class BroadcastResultResultsItem:
    """
    Attributes:
        index (int):
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        status (BroadcastResultResultsItemStatus):
    """

    index: int
    txid: str
    status: BroadcastResultResultsItemStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        txid = self.txid

        status: str = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "txid": txid,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        index = d.pop("index")

        txid = d.pop("txid")

        status = check_broadcast_result_results_item_status(d.pop("status"))

        broadcast_result_results_item = cls(
            index=index,
            txid=txid,
            status=status,
        )

        broadcast_result_results_item.additional_properties = d
        return broadcast_result_results_item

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
