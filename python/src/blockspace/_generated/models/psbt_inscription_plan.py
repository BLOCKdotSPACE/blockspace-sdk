from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network import Network, check_network

if TYPE_CHECKING:
    from ..models.psbt_commit import PsbtCommit
    from ..models.psbt_inscription_plan_totals import PsbtInscriptionPlanTotals
    from ..models.psbt_reveal import PsbtReveal


T = TypeVar("T", bound="PsbtInscriptionPlan")


@_attrs_define
class PsbtInscriptionPlan:
    """
    Attributes:
        network (Network): A Bitcoin network.
        fee_rate (float):
        reveal_public_key (str): A 32-byte x-only (BIP340) public key, lowercase hex.
        commit (PsbtCommit):
        reveals (list[PsbtReveal]):
        totals (PsbtInscriptionPlanTotals):
    """

    network: Network
    fee_rate: float
    reveal_public_key: str
    commit: PsbtCommit
    reveals: list[PsbtReveal]
    totals: PsbtInscriptionPlanTotals
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network: str = self.network

        fee_rate = self.fee_rate

        reveal_public_key = self.reveal_public_key

        commit = self.commit.to_dict()

        reveals = []
        for reveals_item_data in self.reveals:
            reveals_item = reveals_item_data.to_dict()
            reveals.append(reveals_item)

        totals = self.totals.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network": network,
                "fee_rate": fee_rate,
                "reveal_public_key": reveal_public_key,
                "commit": commit,
                "reveals": reveals,
                "totals": totals,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.psbt_commit import PsbtCommit
        from ..models.psbt_inscription_plan_totals import PsbtInscriptionPlanTotals
        from ..models.psbt_reveal import PsbtReveal

        d = dict(src_dict)
        network = check_network(d.pop("network"))

        fee_rate = d.pop("fee_rate")

        reveal_public_key = d.pop("reveal_public_key")

        commit = PsbtCommit.from_dict(d.pop("commit"))

        reveals = []
        _reveals = d.pop("reveals")
        for reveals_item_data in _reveals:
            reveals_item = PsbtReveal.from_dict(reveals_item_data)

            reveals.append(reveals_item)

        totals = PsbtInscriptionPlanTotals.from_dict(d.pop("totals"))

        psbt_inscription_plan = cls(
            network=network,
            fee_rate=fee_rate,
            reveal_public_key=reveal_public_key,
            commit=commit,
            reveals=reveals,
            totals=totals,
        )

        psbt_inscription_plan.additional_properties = d
        return psbt_inscription_plan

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
