from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.health_networks_item_chain import (
    HealthNetworksItemChain,
    check_health_networks_item_chain,
)
from ..models.network import Network, check_network

if TYPE_CHECKING:
    from ..models.capability_status import CapabilityStatus


T = TypeVar("T", bound="HealthNetworksItem")


@_attrs_define
class HealthNetworksItem:
    """
    Attributes:
        chain (HealthNetworksItemChain):
        network (Network): A Bitcoin network.
        capabilities (list[CapabilityStatus]):
    """

    chain: HealthNetworksItemChain
    network: Network
    capabilities: list[CapabilityStatus]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chain: str = self.chain

        network: str = self.network

        capabilities = []
        for capabilities_item_data in self.capabilities:
            capabilities_item = capabilities_item_data.to_dict()
            capabilities.append(capabilities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chain": chain,
                "network": network,
                "capabilities": capabilities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.capability_status import CapabilityStatus

        d = dict(src_dict)
        chain = check_health_networks_item_chain(d.pop("chain"))

        network = check_network(d.pop("network"))

        capabilities = []
        _capabilities = d.pop("capabilities")
        for capabilities_item_data in _capabilities:
            capabilities_item = CapabilityStatus.from_dict(capabilities_item_data)

            capabilities.append(capabilities_item)

        health_networks_item = cls(
            chain=chain,
            network=network,
            capabilities=capabilities,
        )

        health_networks_item.additional_properties = d
        return health_networks_item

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
