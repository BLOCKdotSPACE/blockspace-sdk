from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.batch_item_input import BatchItemInput


T = TypeVar("T", bound="CreateBatchRequest")


@_attrs_define
class CreateBatchRequest:
    """
    Attributes:
        items (list[BatchItemInput]):
        fee_rate (float): Fee rate in sat/vB, used for the commit and every reveal.
        postage_sats (int | Unset): Value of each reveal's inscription output, in sats. Absent means 546. Must be at
            least the recipient address type's dust limit (P2TR 330, P2WPKH 294, P2SH 540, P2PKH 546).
    """

    items: list[BatchItemInput]
    fee_rate: float
    postage_sats: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        fee_rate = self.fee_rate

        postage_sats = self.postage_sats

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "fee_rate": fee_rate,
            }
        )
        if postage_sats is not UNSET:
            field_dict["postage_sats"] = postage_sats

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.batch_item_input import BatchItemInput

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = BatchItemInput.from_dict(items_item_data)

            items.append(items_item)

        fee_rate = d.pop("fee_rate")

        postage_sats = d.pop("postage_sats", UNSET)

        create_batch_request = cls(
            items=items,
            fee_rate=fee_rate,
            postage_sats=postage_sats,
        )

        return create_batch_request
