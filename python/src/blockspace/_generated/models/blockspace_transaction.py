from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.token_entry import TokenEntry


T = TypeVar("T", bound="BlockspaceTransaction")


@_attrs_define
class BlockspaceTransaction:
    """
    Attributes:
        height (int):
        tx_index (int):
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        size (int):
        vsize (int):
        weight (int):
        fee_sats (int):
        entries (list[TokenEntry]): Every token's entry in this transaction.
    """

    height: int
    tx_index: int
    txid: str
    size: int
    vsize: int
    weight: int
    fee_sats: int
    entries: list[TokenEntry]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        tx_index = self.tx_index

        txid = self.txid

        size = self.size

        vsize = self.vsize

        weight = self.weight

        fee_sats = self.fee_sats

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "tx_index": tx_index,
                "txid": txid,
                "size": size,
                "vsize": vsize,
                "weight": weight,
                "fee_sats": fee_sats,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.token_entry import TokenEntry

        d = dict(src_dict)
        height = d.pop("height")

        tx_index = d.pop("tx_index")

        txid = d.pop("txid")

        size = d.pop("size")

        vsize = d.pop("vsize")

        weight = d.pop("weight")

        fee_sats = d.pop("fee_sats")

        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = TokenEntry.from_dict(entries_item_data)

            entries.append(entries_item)

        blockspace_transaction = cls(
            height=height,
            tx_index=tx_index,
            txid=txid,
            size=size,
            vsize=vsize,
            weight=weight,
            fee_sats=fee_sats,
            entries=entries,
        )

        blockspace_transaction.additional_properties = d
        return blockspace_transaction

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
