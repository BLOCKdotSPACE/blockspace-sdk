from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnalyticsSummaryBooksAdditionalProperty")


@_attrs_define
class AnalyticsSummaryBooksAdditionalProperty:
    """
    Attributes:
        bytes_ (float):
        protocols (int):
        measured_protocols (int):
        complete (bool):
    """

    bytes_: float
    protocols: int
    measured_protocols: int
    complete: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        protocols = self.protocols

        measured_protocols = self.measured_protocols

        complete = self.complete

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bytes": bytes_,
                "protocols": protocols,
                "measured_protocols": measured_protocols,
                "complete": complete,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        protocols = d.pop("protocols")

        measured_protocols = d.pop("measured_protocols")

        complete = d.pop("complete")

        analytics_summary_books_additional_property = cls(
            bytes_=bytes_,
            protocols=protocols,
            measured_protocols=measured_protocols,
            complete=complete,
        )

        analytics_summary_books_additional_property.additional_properties = d
        return analytics_summary_books_additional_property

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
