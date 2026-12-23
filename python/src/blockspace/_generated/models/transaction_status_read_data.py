from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transaction_status_read_data_status import (
    TransactionStatusReadDataStatus,
    check_transaction_status_read_data_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TransactionStatusReadData")


@_attrs_define
class TransactionStatusReadData:
    """
    Attributes:
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        status (TransactionStatusReadDataStatus):
        block_hash (str | Unset): The block that holds it (confirmed only).
        block_height (int | Unset): That block's height (confirmed only).
        confirmations (int | Unset): Blocks on top
    """

    txid: str
    status: TransactionStatusReadDataStatus
    block_hash: str | Unset = UNSET
    block_height: int | Unset = UNSET
    confirmations: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        txid = self.txid

        status: str = self.status

        block_hash = self.block_hash

        block_height = self.block_height

        confirmations = self.confirmations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txid": txid,
                "status": status,
            }
        )
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if block_height is not UNSET:
            field_dict["block_height"] = block_height
        if confirmations is not UNSET:
            field_dict["confirmations"] = confirmations

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        txid = d.pop("txid")

        status = check_transaction_status_read_data_status(d.pop("status"))

        block_hash = d.pop("block_hash", UNSET)

        block_height = d.pop("block_height", UNSET)

        confirmations = d.pop("confirmations", UNSET)

        transaction_status_read_data = cls(
            txid=txid,
            status=status,
            block_hash=block_hash,
            block_height=block_height,
            confirmations=confirmations,
        )

        transaction_status_read_data.additional_properties = d
        return transaction_status_read_data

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
