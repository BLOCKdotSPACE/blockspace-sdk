from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network import Network, check_network

if TYPE_CHECKING:
    from ..models.fees_sources_item import FeesSourcesItem


T = TypeVar("T", bound="Fees")


@_attrs_define
class Fees:
    """
    Attributes:
        network (Network): A Bitcoin network.
        slow (float | None): sat/vB for confirmation within about a day.
        normal (float | None): sat/vB for about half an hour.
        fast (float | None): sat/vB for the next block.
        minimum (float | None): The mempool's minimum (sat/vB).
        estimated (bool): False when the network has no fee market (a private signet) and every tier is the node's
            floor.
        relay_floor (float | None): Lowest rate our Libre Relay node accepts (mainnet only); null when no Libre Relay
            reading is available.
        fetched_at (datetime.datetime):
        sources (list[FeesSourcesItem]): Which estimators answered; never their addresses.
    """

    network: Network
    slow: float | None
    normal: float | None
    fast: float | None
    minimum: float | None
    estimated: bool
    relay_floor: float | None
    fetched_at: datetime.datetime
    sources: list[FeesSourcesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network: str = self.network

        slow: float | None
        slow = self.slow

        normal: float | None
        normal = self.normal

        fast: float | None
        fast = self.fast

        minimum: float | None
        minimum = self.minimum

        estimated = self.estimated

        relay_floor: float | None
        relay_floor = self.relay_floor

        fetched_at = self.fetched_at.isoformat()

        sources = []
        for sources_item_data in self.sources:
            sources_item = sources_item_data.to_dict()
            sources.append(sources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network": network,
                "slow": slow,
                "normal": normal,
                "fast": fast,
                "minimum": minimum,
                "estimated": estimated,
                "relay_floor": relay_floor,
                "fetched_at": fetched_at,
                "sources": sources,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.fees_sources_item import FeesSourcesItem

        d = dict(src_dict)
        network = check_network(d.pop("network"))

        def _parse_slow(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        slow = _parse_slow(d.pop("slow"))

        def _parse_normal(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        normal = _parse_normal(d.pop("normal"))

        def _parse_fast(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        fast = _parse_fast(d.pop("fast"))

        def _parse_minimum(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        minimum = _parse_minimum(d.pop("minimum"))

        estimated = d.pop("estimated")

        def _parse_relay_floor(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        relay_floor = _parse_relay_floor(d.pop("relay_floor"))

        fetched_at = datetime.datetime.fromisoformat(d.pop("fetched_at"))

        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:
            sources_item = FeesSourcesItem.from_dict(sources_item_data)

            sources.append(sources_item)

        fees = cls(
            network=network,
            slow=slow,
            normal=normal,
            fast=fast,
            minimum=minimum,
            estimated=estimated,
            relay_floor=relay_floor,
            fetched_at=fetched_at,
            sources=sources,
        )

        fees.additional_properties = d
        return fees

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
