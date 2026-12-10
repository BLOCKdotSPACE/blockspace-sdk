from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.growth_bucket import GrowthBucket


T = TypeVar("T", bound="Growth")


@_attrs_define
class Growth:
    """
    Attributes:
        bucket (int):
        clipped_to (int):
        last_bucket_partial (bool):
        series (list[GrowthBucket]):
    """

    bucket: int
    clipped_to: int
    last_bucket_partial: bool
    series: list[GrowthBucket]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        clipped_to = self.clipped_to

        last_bucket_partial = self.last_bucket_partial

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucket": bucket,
                "clipped_to": clipped_to,
                "last_bucket_partial": last_bucket_partial,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.growth_bucket import GrowthBucket

        d = dict(src_dict)
        bucket = d.pop("bucket")

        clipped_to = d.pop("clipped_to")

        last_bucket_partial = d.pop("last_bucket_partial")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = GrowthBucket.from_dict(series_item_data)

            series.append(series_item)

        growth = cls(
            bucket=bucket,
            clipped_to=clipped_to,
            last_bucket_partial=last_bucket_partial,
            series=series,
        )

        growth.additional_properties = d
        return growth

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
