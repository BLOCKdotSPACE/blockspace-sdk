from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.batch_status import BatchStatus, check_batch_status
from ..models.test_network import TestNetwork, check_test_network

if TYPE_CHECKING:
    from ..models.batch_detail_commit_type_0 import BatchDetailCommitType0
    from ..models.batch_detail_payments_item import BatchDetailPaymentsItem
    from ..models.batch_item import BatchItem


T = TypeVar("T", bound="BatchDetail")


@_attrs_define
class BatchDetail:
    """
    Attributes:
        id (str):
        network (TestNetwork): A Bitcoin test network.
        status (BatchStatus): Forward-only: `pending` (waiting for funding) → `funded` → `committing` → `committed` →
            `revealing` → `completed`, or `failed`.
        payment_address (str): Fund this P2TR address with `total_required_sats`; the ledger holds its key.
        total_required_sats (int):
        per_inscription_sats (int):
        count (int):
        failed_reason (None | str):
        refund_eligible (bool | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        items (list[BatchItem]):
        payments (list[BatchDetailPaymentsItem]):
        commit (BatchDetailCommitType0 | None):
    """

    id: str
    network: TestNetwork
    status: BatchStatus
    payment_address: str
    total_required_sats: int
    per_inscription_sats: int
    count: int
    failed_reason: None | str
    refund_eligible: bool | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    items: list[BatchItem]
    payments: list[BatchDetailPaymentsItem]
    commit: BatchDetailCommitType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.batch_detail_commit_type_0 import BatchDetailCommitType0

        id = self.id

        network: str = self.network

        status: str = self.status

        payment_address = self.payment_address

        total_required_sats = self.total_required_sats

        per_inscription_sats = self.per_inscription_sats

        count = self.count

        failed_reason: None | str
        failed_reason = self.failed_reason

        refund_eligible: bool | None
        refund_eligible = self.refund_eligible

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        payments = []
        for payments_item_data in self.payments:
            payments_item = payments_item_data.to_dict()
            payments.append(payments_item)

        commit: dict[str, Any] | None
        if isinstance(self.commit, BatchDetailCommitType0):
            commit = self.commit.to_dict()
        else:
            commit = self.commit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "network": network,
                "status": status,
                "payment_address": payment_address,
                "total_required_sats": total_required_sats,
                "per_inscription_sats": per_inscription_sats,
                "count": count,
                "failed_reason": failed_reason,
                "refund_eligible": refund_eligible,
                "created_at": created_at,
                "updated_at": updated_at,
                "items": items,
                "payments": payments,
                "commit": commit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.batch_detail_commit_type_0 import BatchDetailCommitType0
        from ..models.batch_detail_payments_item import BatchDetailPaymentsItem
        from ..models.batch_item import BatchItem

        d = dict(src_dict)
        id = d.pop("id")

        network = check_test_network(d.pop("network"))

        status = check_batch_status(d.pop("status"))

        payment_address = d.pop("payment_address")

        total_required_sats = d.pop("total_required_sats")

        per_inscription_sats = d.pop("per_inscription_sats")

        count = d.pop("count")

        def _parse_failed_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failed_reason = _parse_failed_reason(d.pop("failed_reason"))

        def _parse_refund_eligible(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        refund_eligible = _parse_refund_eligible(d.pop("refund_eligible"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = BatchItem.from_dict(items_item_data)

            items.append(items_item)

        payments = []
        _payments = d.pop("payments")
        for payments_item_data in _payments:
            payments_item = BatchDetailPaymentsItem.from_dict(payments_item_data)

            payments.append(payments_item)

        def _parse_commit(data: object) -> BatchDetailCommitType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commit_type_0 = BatchDetailCommitType0.from_dict(data)

                return commit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BatchDetailCommitType0 | None, data)

        commit = _parse_commit(d.pop("commit"))

        batch_detail = cls(
            id=id,
            network=network,
            status=status,
            payment_address=payment_address,
            total_required_sats=total_required_sats,
            per_inscription_sats=per_inscription_sats,
            count=count,
            failed_reason=failed_reason,
            refund_eligible=refund_eligible,
            created_at=created_at,
            updated_at=updated_at,
            items=items,
            payments=payments,
            commit=commit,
        )

        batch_detail.additional_properties = d
        return batch_detail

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
