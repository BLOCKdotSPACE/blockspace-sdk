from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.test_network import TestNetwork, check_test_network

if TYPE_CHECKING:
    from ..models.ticker_check_deploy_type_0 import TickerCheckDeployType0


T = TypeVar("T", bound="TickerCheck")


@_attrs_define
class TickerCheck:
    """
    Attributes:
        ticker (str):
        network (TestNetwork): A Bitcoin test network.
        exists (bool):
        deploy (None | TickerCheckDeployType0):
    """

    ticker: str
    network: TestNetwork
    exists: bool
    deploy: None | TickerCheckDeployType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ticker_check_deploy_type_0 import TickerCheckDeployType0

        ticker = self.ticker

        network: str = self.network

        exists = self.exists

        deploy: dict[str, Any] | None
        if isinstance(self.deploy, TickerCheckDeployType0):
            deploy = self.deploy.to_dict()
        else:
            deploy = self.deploy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ticker": ticker,
                "network": network,
                "exists": exists,
                "deploy": deploy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ticker_check_deploy_type_0 import TickerCheckDeployType0

        d = dict(src_dict)
        ticker = d.pop("ticker")

        network = check_test_network(d.pop("network"))

        exists = d.pop("exists")

        def _parse_deploy(data: object) -> None | TickerCheckDeployType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deploy_type_0 = TickerCheckDeployType0.from_dict(data)

                return deploy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TickerCheckDeployType0, data)

        deploy = _parse_deploy(d.pop("deploy"))

        ticker_check = cls(
            ticker=ticker,
            network=network,
            exists=exists,
            deploy=deploy,
        )

        ticker_check.additional_properties = d
        return ticker_check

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
