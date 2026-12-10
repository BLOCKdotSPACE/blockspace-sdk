from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateBrc20DeployRequest")


@_attrs_define
class CreateBrc20DeployRequest:
    """
    Attributes:
        ticker (str): Upper-cased by the server.
        max_supply (str): Up to 2.1e15.
        amount_per_mint (str): At most `max_supply`.
    """

    ticker: str
    max_supply: str
    amount_per_mint: str

    def to_dict(self) -> dict[str, Any]:
        ticker = self.ticker

        max_supply = self.max_supply

        amount_per_mint = self.amount_per_mint

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ticker": ticker,
                "max_supply": max_supply,
                "amount_per_mint": amount_per_mint,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        ticker = d.pop("ticker")

        max_supply = d.pop("max_supply")

        amount_per_mint = d.pop("amount_per_mint")

        create_brc_20_deploy_request = cls(
            ticker=ticker,
            max_supply=max_supply,
            amount_per_mint=amount_per_mint,
        )

        return create_brc_20_deploy_request
