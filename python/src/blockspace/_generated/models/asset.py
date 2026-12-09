from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Asset")


@_attrs_define
class Asset:
    """
    Attributes:
        protocol (str): `rune`, `inscription`, `bitmap`, `brc20`, `alkane`, `arc20`, `src20`, `tap`, `xcp_asset`, …
        asset_id (str): The protocol's own id: `840000:1` for a rune, `<txid>i0` for an inscription, `0.bitmap`, a
            BRC-20 tick, …
        source (str):
        number (int | None): The protocol's sequence number (inscription number, bitmap number) when it has one.
        name (None | str):
        symbol (None | str):
        decimals (int):
        created_height (int | None):
        created_txid (None | str):
        max_supply (None | str): Null when the protocol has no cap.
    """

    protocol: str
    asset_id: str
    source: str
    number: int | None
    name: None | str
    symbol: None | str
    decimals: int
    created_height: int | None
    created_txid: None | str
    max_supply: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        asset_id = self.asset_id

        source = self.source

        number: int | None
        number = self.number

        name: None | str
        name = self.name

        symbol: None | str
        symbol = self.symbol

        decimals = self.decimals

        created_height: int | None
        created_height = self.created_height

        created_txid: None | str
        created_txid = self.created_txid

        max_supply: None | str
        max_supply = self.max_supply

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "asset_id": asset_id,
                "source": source,
                "number": number,
                "name": name,
                "symbol": symbol,
                "decimals": decimals,
                "created_height": created_height,
                "created_txid": created_txid,
                "max_supply": max_supply,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        asset_id = d.pop("asset_id")

        source = d.pop("source")

        def _parse_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        number = _parse_number(d.pop("number"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_symbol(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        symbol = _parse_symbol(d.pop("symbol"))

        decimals = d.pop("decimals")

        def _parse_created_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_height = _parse_created_height(d.pop("created_height"))

        def _parse_created_txid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_txid = _parse_created_txid(d.pop("created_txid"))

        def _parse_max_supply(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        max_supply = _parse_max_supply(d.pop("max_supply"))

        asset = cls(
            protocol=protocol,
            asset_id=asset_id,
            source=source,
            number=number,
            name=name,
            symbol=symbol,
            decimals=decimals,
            created_height=created_height,
            created_txid=created_txid,
            max_supply=max_supply,
        )

        asset.additional_properties = d
        return asset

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
