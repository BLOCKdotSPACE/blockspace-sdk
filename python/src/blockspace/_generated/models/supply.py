from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Supply")


@_attrs_define
class Supply:
    """
    Attributes:
        protocol (str):
        asset_id (str):
        source (str):
        block_height (int): Height of the last supply change.
        minted (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide by
            10^decimals to display.
        burned (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide by
            10^decimals to display.
        circulating (str): An integer amount as a decimal string (it can exceed 2^53). In the asset's base units; divide
            by 10^decimals to display.
        mints (int):
        burns (int):
    """

    protocol: str
    asset_id: str
    source: str
    block_height: int
    minted: str
    burned: str
    circulating: str
    mints: int
    burns: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        asset_id = self.asset_id

        source = self.source

        block_height = self.block_height

        minted = self.minted

        burned = self.burned

        circulating = self.circulating

        mints = self.mints

        burns = self.burns

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "asset_id": asset_id,
                "source": source,
                "block_height": block_height,
                "minted": minted,
                "burned": burned,
                "circulating": circulating,
                "mints": mints,
                "burns": burns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        asset_id = d.pop("asset_id")

        source = d.pop("source")

        block_height = d.pop("block_height")

        minted = d.pop("minted")

        burned = d.pop("burned")

        circulating = d.pop("circulating")

        mints = d.pop("mints")

        burns = d.pop("burns")

        supply = cls(
            protocol=protocol,
            asset_id=asset_id,
            source=source,
            block_height=block_height,
            minted=minted,
            burned=burned,
            circulating=circulating,
            mints=mints,
            burns=burns,
        )

        supply.additional_properties = d
        return supply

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
