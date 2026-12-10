from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.psbt_estimate_request_change_address_type import (
    PsbtEstimateRequestChangeAddressType,
    check_psbt_estimate_request_change_address_type,
)
from ..models.psbt_estimate_request_funding_input_type import (
    PsbtEstimateRequestFundingInputType,
    check_psbt_estimate_request_funding_input_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inscription_item import InscriptionItem


T = TypeVar("T", bound="PsbtEstimateRequest")


@_attrs_define
class PsbtEstimateRequest:
    """
    Attributes:
        items (list[InscriptionItem]):
        fee_rate (float): Fee rate in sat/vB, used for the commit and every reveal.
        postage_sats (int | Unset): Value of each reveal's inscription output, in sats. Absent means 546. Must be at
            least the recipient address type's dust limit (P2TR 330, P2WPKH 294, P2SH 540, P2PKH 546).
        funding_input_type (PsbtEstimateRequestFundingInputType | Unset): Script type of the funding inputs. Absent
            means `p2tr`.
        funding_input_count (int | Unset): How many funding inputs. Absent means 1.
        change_address_type (PsbtEstimateRequestChangeAddressType | Unset): Script type of the change output. Absent
            means `p2tr`.
    """

    items: list[InscriptionItem]
    fee_rate: float
    postage_sats: int | Unset = UNSET
    funding_input_type: PsbtEstimateRequestFundingInputType | Unset = UNSET
    funding_input_count: int | Unset = UNSET
    change_address_type: PsbtEstimateRequestChangeAddressType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        fee_rate = self.fee_rate

        postage_sats = self.postage_sats

        funding_input_type: str | Unset = UNSET
        if not isinstance(self.funding_input_type, Unset):
            funding_input_type = self.funding_input_type

        funding_input_count = self.funding_input_count

        change_address_type: str | Unset = UNSET
        if not isinstance(self.change_address_type, Unset):
            change_address_type = self.change_address_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "fee_rate": fee_rate,
            }
        )
        if postage_sats is not UNSET:
            field_dict["postage_sats"] = postage_sats
        if funding_input_type is not UNSET:
            field_dict["funding_input_type"] = funding_input_type
        if funding_input_count is not UNSET:
            field_dict["funding_input_count"] = funding_input_count
        if change_address_type is not UNSET:
            field_dict["change_address_type"] = change_address_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inscription_item import InscriptionItem

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = InscriptionItem.from_dict(items_item_data)

            items.append(items_item)

        fee_rate = d.pop("fee_rate")

        postage_sats = d.pop("postage_sats", UNSET)

        _funding_input_type = d.pop("funding_input_type", UNSET)
        funding_input_type: PsbtEstimateRequestFundingInputType | Unset
        if isinstance(_funding_input_type, Unset):
            funding_input_type = UNSET
        else:
            funding_input_type = check_psbt_estimate_request_funding_input_type(
                _funding_input_type
            )

        funding_input_count = d.pop("funding_input_count", UNSET)

        _change_address_type = d.pop("change_address_type", UNSET)
        change_address_type: PsbtEstimateRequestChangeAddressType | Unset
        if isinstance(_change_address_type, Unset):
            change_address_type = UNSET
        else:
            change_address_type = check_psbt_estimate_request_change_address_type(
                _change_address_type
            )

        psbt_estimate_request = cls(
            items=items,
            fee_rate=fee_rate,
            postage_sats=postage_sats,
            funding_input_type=funding_input_type,
            funding_input_count=funding_input_count,
            change_address_type=change_address_type,
        )

        return psbt_estimate_request
