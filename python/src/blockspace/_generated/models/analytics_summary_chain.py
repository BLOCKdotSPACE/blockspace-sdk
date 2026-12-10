from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalyticsSummaryChain")


@_attrs_define
class AnalyticsSummaryChain:
    """
    Attributes:
        blocks (int):
        max_height (int):
        bytes_ (int):
        vbytes (int):
        fees_sats (int):
        txs (int):
    """

    blocks: int
    max_height: int
    bytes_: int
    vbytes: int
    fees_sats: int
    txs: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blocks = self.blocks

        max_height = self.max_height

        bytes_ = self.bytes_

        vbytes = self.vbytes

        fees_sats = self.fees_sats

        txs = self.txs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "blocks": blocks,
                "max_height": max_height,
                "bytes": bytes_,
                "vbytes": vbytes,
                "fees_sats": fees_sats,
                "txs": txs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        blocks = d.pop("blocks")

        max_height = d.pop("max_height")

        bytes_ = d.pop("bytes")

        vbytes = d.pop("vbytes")

        fees_sats = d.pop("fees_sats")

        txs = d.pop("txs")

        analytics_summary_chain = cls(
            blocks=blocks,
            max_height=max_height,
            bytes_=bytes_,
            vbytes=vbytes,
            fees_sats=fees_sats,
            txs=txs,
        )

        analytics_summary_chain.additional_properties = d
        return analytics_summary_chain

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
