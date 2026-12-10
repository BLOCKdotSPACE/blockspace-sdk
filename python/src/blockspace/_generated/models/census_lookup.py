from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.census_lookup_kind import CensusLookupKind, check_census_lookup_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="CensusLookup")


@_attrs_define
class CensusLookup:
    """
    Attributes:
        kind (CensusLookupKind):
        height (int):
        tx_index (int | None | Unset):
    """

    kind: CensusLookupKind
    height: int
    tx_index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        height = self.height

        tx_index: int | None | Unset
        if isinstance(self.tx_index, Unset):
            tx_index = UNSET
        else:
            tx_index = self.tx_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "height": height,
            }
        )
        if tx_index is not UNSET:
            field_dict["tx_index"] = tx_index

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_census_lookup_kind(d.pop("kind"))

        height = d.pop("height")

        def _parse_tx_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_index = _parse_tx_index(d.pop("tx_index", UNSET))

        census_lookup = cls(
            kind=kind,
            height=height,
            tx_index=tx_index,
        )

        census_lookup.additional_properties = d
        return census_lookup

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
