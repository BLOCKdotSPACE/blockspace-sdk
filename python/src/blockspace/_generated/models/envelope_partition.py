from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvelopePartition")


@_attrs_define
class EnvelopePartition:
    """
    Attributes:
        partition (str):
        envelopes (int):
        bytes_ (float):
        first_height (int | None | Unset):
        last_height (int | None | Unset):
    """

    partition: str
    envelopes: int
    bytes_: float
    first_height: int | None | Unset = UNSET
    last_height: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        partition = self.partition

        envelopes = self.envelopes

        bytes_ = self.bytes_

        first_height: int | None | Unset
        if isinstance(self.first_height, Unset):
            first_height = UNSET
        else:
            first_height = self.first_height

        last_height: int | None | Unset
        if isinstance(self.last_height, Unset):
            last_height = UNSET
        else:
            last_height = self.last_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "partition": partition,
                "envelopes": envelopes,
                "bytes": bytes_,
            }
        )
        if first_height is not UNSET:
            field_dict["first_height"] = first_height
        if last_height is not UNSET:
            field_dict["last_height"] = last_height

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        partition = d.pop("partition")

        envelopes = d.pop("envelopes")

        bytes_ = d.pop("bytes")

        def _parse_first_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        first_height = _parse_first_height(d.pop("first_height", UNSET))

        def _parse_last_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_height = _parse_last_height(d.pop("last_height", UNSET))

        envelope_partition = cls(
            partition=partition,
            envelopes=envelopes,
            bytes_=bytes_,
            first_height=first_height,
            last_height=last_height,
        )

        envelope_partition.additional_properties = d
        return envelope_partition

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
