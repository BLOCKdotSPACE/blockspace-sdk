from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.brc_20_deploy_status import Brc20DeployStatus, check_brc_20_deploy_status

T = TypeVar("T", bound="TickerCheckDeployType0")


@_attrs_define
class TickerCheckDeployType0:
    """
    Attributes:
        max_supply (str):
        amount_per_mint (str):
        status (Brc20DeployStatus):
        deployed_at (datetime.datetime):
    """

    max_supply: str
    amount_per_mint: str
    status: Brc20DeployStatus
    deployed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_supply = self.max_supply

        amount_per_mint = self.amount_per_mint

        status: str = self.status

        deployed_at = self.deployed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "max_supply": max_supply,
                "amount_per_mint": amount_per_mint,
                "status": status,
                "deployed_at": deployed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        max_supply = d.pop("max_supply")

        amount_per_mint = d.pop("amount_per_mint")

        status = check_brc_20_deploy_status(d.pop("status"))

        deployed_at = datetime.datetime.fromisoformat(d.pop("deployed_at"))

        ticker_check_deploy_type_0 = cls(
            max_supply=max_supply,
            amount_per_mint=amount_per_mint,
            status=status,
            deployed_at=deployed_at,
        )

        ticker_check_deploy_type_0.additional_properties = d
        return ticker_check_deploy_type_0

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
