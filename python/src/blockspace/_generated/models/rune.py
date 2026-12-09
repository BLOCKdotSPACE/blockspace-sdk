from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supply import Supply


T = TypeVar("T", bound="Rune")


@_attrs_define
class Rune:
    """
    Attributes:
        rune_id (str): `<block>:<tx>` of the etching.
        name (str): Name without spacers.
        premine (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide by
            10^decimals to display.
        terms_amount (None | str):
        terms_cap (None | str):
        timestamp (int): Unix time of the etching block.
        block_height (int):
        supply (None | Supply | Unset): Present on `getRune`.
    """

    rune_id: str
    name: str
    premine: str
    terms_amount: None | str
    terms_cap: None | str
    timestamp: int
    block_height: int
    supply: None | Supply | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.supply import Supply

        rune_id = self.rune_id

        name = self.name

        premine = self.premine

        terms_amount: None | str
        terms_amount = self.terms_amount

        terms_cap: None | str
        terms_cap = self.terms_cap

        timestamp = self.timestamp

        block_height = self.block_height

        supply: dict[str, Any] | None | Unset
        if isinstance(self.supply, Unset):
            supply = UNSET
        elif isinstance(self.supply, Supply):
            supply = self.supply.to_dict()
        else:
            supply = self.supply

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rune_id": rune_id,
                "name": name,
                "premine": premine,
                "terms_amount": terms_amount,
                "terms_cap": terms_cap,
                "timestamp": timestamp,
                "block_height": block_height,
            }
        )
        if supply is not UNSET:
            field_dict["supply"] = supply

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supply import Supply

        d = dict(src_dict)
        rune_id = d.pop("rune_id")

        name = d.pop("name")

        premine = d.pop("premine")

        def _parse_terms_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        terms_amount = _parse_terms_amount(d.pop("terms_amount"))

        def _parse_terms_cap(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        terms_cap = _parse_terms_cap(d.pop("terms_cap"))

        timestamp = d.pop("timestamp")

        block_height = d.pop("block_height")

        def _parse_supply(data: object) -> None | Supply | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                supply_type_0 = Supply.from_dict(data)

                return supply_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Supply | Unset, data)

        supply = _parse_supply(d.pop("supply", UNSET))

        rune = cls(
            rune_id=rune_id,
            name=name,
            premine=premine,
            terms_amount=terms_amount,
            terms_cap=terms_cap,
            timestamp=timestamp,
            block_height=block_height,
            supply=supply,
        )

        rune.additional_properties = d
        return rune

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
