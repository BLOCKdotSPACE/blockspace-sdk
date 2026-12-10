from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network import Network, check_network

if TYPE_CHECKING:
    from ..models.psbt_estimate_reveals_item import PsbtEstimateRevealsItem


T = TypeVar("T", bound="PsbtEstimate")


@_attrs_define
class PsbtEstimate:
    """
    Attributes:
        network (Network): A Bitcoin network.
        fee_rate (float):
        commit_vsize (int): Commit vsize once signed, for the assumed inputs and one change output.
        commit_fee_sats (int):
        reveals (list[PsbtEstimateRevealsItem]):
        reveal_fees_sats (int):
        postage_sats (int): Total postage over all items.
        required_sats (int): Sats the funding inputs must hold at least: commit outputs plus commit fee. Change is
            whatever is above it.
    """

    network: Network
    fee_rate: float
    commit_vsize: int
    commit_fee_sats: int
    reveals: list[PsbtEstimateRevealsItem]
    reveal_fees_sats: int
    postage_sats: int
    required_sats: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network: str = self.network

        fee_rate = self.fee_rate

        commit_vsize = self.commit_vsize

        commit_fee_sats = self.commit_fee_sats

        reveals = []
        for reveals_item_data in self.reveals:
            reveals_item = reveals_item_data.to_dict()
            reveals.append(reveals_item)

        reveal_fees_sats = self.reveal_fees_sats

        postage_sats = self.postage_sats

        required_sats = self.required_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network": network,
                "fee_rate": fee_rate,
                "commit_vsize": commit_vsize,
                "commit_fee_sats": commit_fee_sats,
                "reveals": reveals,
                "reveal_fees_sats": reveal_fees_sats,
                "postage_sats": postage_sats,
                "required_sats": required_sats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.psbt_estimate_reveals_item import PsbtEstimateRevealsItem

        d = dict(src_dict)
        network = check_network(d.pop("network"))

        fee_rate = d.pop("fee_rate")

        commit_vsize = d.pop("commit_vsize")

        commit_fee_sats = d.pop("commit_fee_sats")

        reveals = []
        _reveals = d.pop("reveals")
        for reveals_item_data in _reveals:
            reveals_item = PsbtEstimateRevealsItem.from_dict(reveals_item_data)

            reveals.append(reveals_item)

        reveal_fees_sats = d.pop("reveal_fees_sats")

        postage_sats = d.pop("postage_sats")

        required_sats = d.pop("required_sats")

        psbt_estimate = cls(
            network=network,
            fee_rate=fee_rate,
            commit_vsize=commit_vsize,
            commit_fee_sats=commit_fee_sats,
            reveals=reveals,
            reveal_fees_sats=reveal_fees_sats,
            postage_sats=postage_sats,
            required_sats=required_sats,
        )

        psbt_estimate.additional_properties = d
        return psbt_estimate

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
