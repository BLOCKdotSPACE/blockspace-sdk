from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestTransactionsResultResultsItem")


@_attrs_define
class TestTransactionsResultResultsItem:
    """
    Attributes:
        index (int):
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        allowed (bool): Whether the node would accept it into its mempool.
        wtxid (str | Unset): A transaction id, 64 lowercase hex characters (display byte order).
        vsize (int | Unset): Virtual size in vbytes (when allowed).
        fee_sats (int | Unset): The transaction's fee in satoshis (when allowed).
        reject_reason (str | Unset): The node's reason (bitcoind `reject-reason`, or `package-error` for the package as
            a whole).
    """

    index: int
    txid: str
    allowed: bool
    wtxid: str | Unset = UNSET
    vsize: int | Unset = UNSET
    fee_sats: int | Unset = UNSET
    reject_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        txid = self.txid

        allowed = self.allowed

        wtxid = self.wtxid

        vsize = self.vsize

        fee_sats = self.fee_sats

        reject_reason = self.reject_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "txid": txid,
                "allowed": allowed,
            }
        )
        if wtxid is not UNSET:
            field_dict["wtxid"] = wtxid
        if vsize is not UNSET:
            field_dict["vsize"] = vsize
        if fee_sats is not UNSET:
            field_dict["fee_sats"] = fee_sats
        if reject_reason is not UNSET:
            field_dict["reject_reason"] = reject_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        index = d.pop("index")

        txid = d.pop("txid")

        allowed = d.pop("allowed")

        wtxid = d.pop("wtxid", UNSET)

        vsize = d.pop("vsize", UNSET)

        fee_sats = d.pop("fee_sats", UNSET)

        reject_reason = d.pop("reject_reason", UNSET)

        test_transactions_result_results_item = cls(
            index=index,
            txid=txid,
            allowed=allowed,
            wtxid=wtxid,
            vsize=vsize,
            fee_sats=fee_sats,
            reject_reason=reject_reason,
        )

        test_transactions_result_results_item.additional_properties = d
        return test_transactions_result_results_item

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
