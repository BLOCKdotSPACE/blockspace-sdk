from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.census_bucket_kinds_additional_property import (
        CensusBucketKindsAdditionalProperty,
    )


T = TypeVar("T", bound="CensusBucketKinds")


@_attrs_define
class CensusBucketKinds:
    """Bytes per census kind (frame, outpoints, sequences, amounts, signatures, pubkeys, addresses, script_overhead,
    data_payload, unexplained), split into base and witness bytes.

    """

    additional_properties: dict[str, CensusBucketKindsAdditionalProperty] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.census_bucket_kinds_additional_property import (
            CensusBucketKindsAdditionalProperty,
        )

        d = dict(src_dict)
        census_bucket_kinds = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = CensusBucketKindsAdditionalProperty.from_dict(
                prop_dict
            )

            additional_properties[prop_name] = additional_property

        census_bucket_kinds.additional_properties = additional_properties
        return census_bucket_kinds

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> CensusBucketKindsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: CensusBucketKindsAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
