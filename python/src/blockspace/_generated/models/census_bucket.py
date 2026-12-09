from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.census_bucket_kinds import CensusBucketKinds


T = TypeVar("T", bound="CensusBucket")


@_attrs_define
class CensusBucket:
    """
    Attributes:
        start_height (int):
        blocks (int):
        start_time (int):
        end_time (int):
        total_bytes (int):
        txs (int):
        kinds (CensusBucketKinds): Bytes per census kind (frame, outpoints, sequences, amounts, signatures, pubkeys,
            addresses, script_overhead, data_payload, unexplained), split into base and witness bytes.
    """

    start_height: int
    blocks: int
    start_time: int
    end_time: int
    total_bytes: int
    txs: int
    kinds: CensusBucketKinds
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start_height = self.start_height

        blocks = self.blocks

        start_time = self.start_time

        end_time = self.end_time

        total_bytes = self.total_bytes

        txs = self.txs

        kinds = self.kinds.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "start_height": start_height,
                "blocks": blocks,
                "start_time": start_time,
                "end_time": end_time,
                "total_bytes": total_bytes,
                "txs": txs,
                "kinds": kinds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.census_bucket_kinds import CensusBucketKinds

        d = dict(src_dict)
        start_height = d.pop("start_height")

        blocks = d.pop("blocks")

        start_time = d.pop("start_time")

        end_time = d.pop("end_time")

        total_bytes = d.pop("total_bytes")

        txs = d.pop("txs")

        kinds = CensusBucketKinds.from_dict(d.pop("kinds"))

        census_bucket = cls(
            start_height=start_height,
            blocks=blocks,
            start_time=start_time,
            end_time=end_time,
            total_bytes=total_bytes,
            txs=txs,
            kinds=kinds,
        )

        census_bucket.additional_properties = d
        return census_bucket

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
