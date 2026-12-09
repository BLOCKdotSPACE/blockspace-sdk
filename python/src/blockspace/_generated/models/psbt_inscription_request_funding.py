from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.funding_input import FundingInput


T = TypeVar("T", bound="PsbtInscriptionRequestFunding")


@_attrs_define
class PsbtInscriptionRequestFunding:
    """
    Attributes:
        inputs (list[FundingInput]):
        change_address (str): Receives the change. Must be an address of the path's network.
    """

    inputs: list[FundingInput]
    change_address: str

    def to_dict(self) -> dict[str, Any]:
        inputs = []
        for inputs_item_data in self.inputs:
            inputs_item = inputs_item_data.to_dict()
            inputs.append(inputs_item)

        change_address = self.change_address

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inputs": inputs,
                "change_address": change_address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.funding_input import FundingInput

        d = dict(src_dict)
        inputs = []
        _inputs = d.pop("inputs")
        for inputs_item_data in _inputs:
            inputs_item = FundingInput.from_dict(inputs_item_data)

            inputs.append(inputs_item)

        change_address = d.pop("change_address")

        psbt_inscription_request_funding = cls(
            inputs=inputs,
            change_address=change_address,
        )

        return psbt_inscription_request_funding
