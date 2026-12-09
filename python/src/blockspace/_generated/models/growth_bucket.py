from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GrowthBucket")


@_attrs_define
class GrowthBucket:
    """
    Attributes:
        start_height (int):
        blocks (int):
        start_time (int): Unix time of the bucket's first block.
        end_time (int):
        chain_bytes (int):
        chain_vbytes (int):
        a_bytes (float):
        c_bytes (float):
        txs (int):
        cum_chain_bytes (int):
        cum_a_bytes (float):
        cum_c_bytes (float):
    """

    start_height: int
    blocks: int
    start_time: int
    end_time: int
    chain_bytes: int
    chain_vbytes: int
    a_bytes: float
    c_bytes: float
    txs: int
    cum_chain_bytes: int
    cum_a_bytes: float
    cum_c_bytes: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start_height = self.start_height

        blocks = self.blocks

        start_time = self.start_time

        end_time = self.end_time

        chain_bytes = self.chain_bytes

        chain_vbytes = self.chain_vbytes

        a_bytes = self.a_bytes

        c_bytes = self.c_bytes

        txs = self.txs

        cum_chain_bytes = self.cum_chain_bytes

        cum_a_bytes = self.cum_a_bytes

        cum_c_bytes = self.cum_c_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "start_height": start_height,
                "blocks": blocks,
                "start_time": start_time,
                "end_time": end_time,
                "chain_bytes": chain_bytes,
                "chain_vbytes": chain_vbytes,
                "a_bytes": a_bytes,
                "c_bytes": c_bytes,
                "txs": txs,
                "cum_chain_bytes": cum_chain_bytes,
                "cum_a_bytes": cum_a_bytes,
                "cum_c_bytes": cum_c_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_height = d.pop("start_height")

        blocks = d.pop("blocks")

        start_time = d.pop("start_time")

        end_time = d.pop("end_time")

        chain_bytes = d.pop("chain_bytes")

        chain_vbytes = d.pop("chain_vbytes")

        a_bytes = d.pop("a_bytes")

        c_bytes = d.pop("c_bytes")

        txs = d.pop("txs")

        cum_chain_bytes = d.pop("cum_chain_bytes")

        cum_a_bytes = d.pop("cum_a_bytes")

        cum_c_bytes = d.pop("cum_c_bytes")

        growth_bucket = cls(
            start_height=start_height,
            blocks=blocks,
            start_time=start_time,
            end_time=end_time,
            chain_bytes=chain_bytes,
            chain_vbytes=chain_vbytes,
            a_bytes=a_bytes,
            c_bytes=c_bytes,
            txs=txs,
            cum_chain_bytes=cum_chain_bytes,
            cum_a_bytes=cum_a_bytes,
            cum_c_bytes=cum_c_bytes,
        )

        growth_bucket.additional_properties = d
        return growth_bucket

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
