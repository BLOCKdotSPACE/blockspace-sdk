from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.broadcast_transaction import BroadcastTransaction


T = TypeVar("T", bound="BroadcastRequest")


@_attrs_define
class BroadcastRequest:
    """
    Attributes:
        transactions (list[BroadcastTransaction]):
    """

    transactions: list[BroadcastTransaction]

    def to_dict(self) -> dict[str, Any]:
        transactions = []
        for transactions_item_data in self.transactions:
            transactions_item = transactions_item_data.to_dict()
            transactions.append(transactions_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "transactions": transactions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.broadcast_transaction import BroadcastTransaction

        d = dict(src_dict)
        transactions = []
        _transactions = d.pop("transactions")
        for transactions_item_data in _transactions:
            transactions_item = BroadcastTransaction.from_dict(transactions_item_data)

            transactions.append(transactions_item)

        broadcast_request = cls(
            transactions=transactions,
        )

        return broadcast_request
