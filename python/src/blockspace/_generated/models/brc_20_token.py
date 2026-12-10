from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Brc20Token")


@_attrs_define
class Brc20Token:
    """
    Attributes:
        tick (str): Lower-cased tick.
        original_tick (str):
        max_supply (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide
            by 10^decimals to display.
        limit_per_mint (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units;
            divide by 10^decimals to display.
        minted_supply (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units;
            divide by 10^decimals to display.
        burned_supply (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units;
            divide by 10^decimals to display.
        remaining_supply (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units;
            divide by 10^decimals to display.
        tick_decimals (int):
        amount_decimals (int): Decimals of the amount strings (18 for BRC-20).
        is_self_mint (bool):
        deploy_inscription_id (str):
        deploy_height (int):
    """

    tick: str
    original_tick: str
    max_supply: str
    limit_per_mint: str
    minted_supply: str
    burned_supply: str
    remaining_supply: str
    tick_decimals: int
    amount_decimals: int
    is_self_mint: bool
    deploy_inscription_id: str
    deploy_height: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tick = self.tick

        original_tick = self.original_tick

        max_supply = self.max_supply

        limit_per_mint = self.limit_per_mint

        minted_supply = self.minted_supply

        burned_supply = self.burned_supply

        remaining_supply = self.remaining_supply

        tick_decimals = self.tick_decimals

        amount_decimals = self.amount_decimals

        is_self_mint = self.is_self_mint

        deploy_inscription_id = self.deploy_inscription_id

        deploy_height = self.deploy_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tick": tick,
                "original_tick": original_tick,
                "max_supply": max_supply,
                "limit_per_mint": limit_per_mint,
                "minted_supply": minted_supply,
                "burned_supply": burned_supply,
                "remaining_supply": remaining_supply,
                "tick_decimals": tick_decimals,
                "amount_decimals": amount_decimals,
                "is_self_mint": is_self_mint,
                "deploy_inscription_id": deploy_inscription_id,
                "deploy_height": deploy_height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        tick = d.pop("tick")

        original_tick = d.pop("original_tick")

        max_supply = d.pop("max_supply")

        limit_per_mint = d.pop("limit_per_mint")

        minted_supply = d.pop("minted_supply")

        burned_supply = d.pop("burned_supply")

        remaining_supply = d.pop("remaining_supply")

        tick_decimals = d.pop("tick_decimals")

        amount_decimals = d.pop("amount_decimals")

        is_self_mint = d.pop("is_self_mint")

        deploy_inscription_id = d.pop("deploy_inscription_id")

        deploy_height = d.pop("deploy_height")

        brc_20_token = cls(
            tick=tick,
            original_tick=original_tick,
            max_supply=max_supply,
            limit_per_mint=limit_per_mint,
            minted_supply=minted_supply,
            burned_supply=burned_supply,
            remaining_supply=remaining_supply,
            tick_decimals=tick_decimals,
            amount_decimals=amount_decimals,
            is_self_mint=is_self_mint,
            deploy_inscription_id=deploy_inscription_id,
            deploy_height=deploy_height,
        )

        brc_20_token.additional_properties = d
        return brc_20_token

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
