from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.brc_20_deploy_status import Brc20DeployStatus, check_brc_20_deploy_status
from ..models.test_network import TestNetwork, check_test_network

T = TypeVar("T", bound="Brc20Deploy")


@_attrs_define
class Brc20Deploy:
    """
    Attributes:
        id (str):
        ticker (str):
        network (TestNetwork): A Bitcoin test network.
        max_supply (str):
        amount_per_mint (str):
        status (Brc20DeployStatus):
        deploy_inscription_id (None | str):
        deploy_txid (None | str):
        confirmed_at (datetime.datetime | None):
        created_at (datetime.datetime):
    """

    id: str
    ticker: str
    network: TestNetwork
    max_supply: str
    amount_per_mint: str
    status: Brc20DeployStatus
    deploy_inscription_id: None | str
    deploy_txid: None | str
    confirmed_at: datetime.datetime | None
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        ticker = self.ticker

        network: str = self.network

        max_supply = self.max_supply

        amount_per_mint = self.amount_per_mint

        status: str = self.status

        deploy_inscription_id: None | str
        deploy_inscription_id = self.deploy_inscription_id

        deploy_txid: None | str
        deploy_txid = self.deploy_txid

        confirmed_at: None | str
        if isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "ticker": ticker,
                "network": network,
                "max_supply": max_supply,
                "amount_per_mint": amount_per_mint,
                "status": status,
                "deploy_inscription_id": deploy_inscription_id,
                "deploy_txid": deploy_txid,
                "confirmed_at": confirmed_at,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        ticker = d.pop("ticker")

        network = check_test_network(d.pop("network"))

        max_supply = d.pop("max_supply")

        amount_per_mint = d.pop("amount_per_mint")

        status = check_brc_20_deploy_status(d.pop("status"))

        def _parse_deploy_inscription_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        deploy_inscription_id = _parse_deploy_inscription_id(
            d.pop("deploy_inscription_id")
        )

        def _parse_deploy_txid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        deploy_txid = _parse_deploy_txid(d.pop("deploy_txid"))

        def _parse_confirmed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)

                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmed_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        brc_20_deploy = cls(
            id=id,
            ticker=ticker,
            network=network,
            max_supply=max_supply,
            amount_per_mint=amount_per_mint,
            status=status,
            deploy_inscription_id=deploy_inscription_id,
            deploy_txid=deploy_txid,
            confirmed_at=confirmed_at,
            created_at=created_at,
        )

        brc_20_deploy.additional_properties = d
        return brc_20_deploy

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
