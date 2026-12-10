from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceFreshness")


@_attrs_define
class SourceFreshness:
    """
    Attributes:
        source (str): The indexer source, e.g. `btc_mainnet_runes`.
        indexed_height (int | None): Highest block the source has indexed.
        tip_height (int | None | Unset): The chain tip when known (null until BLOCKSPACE-180 fixes it).
        lag_blocks (int | None | Unset): `tip_height - indexed_height` when both are known.
        as_of_snapshot (bool | Unset): True when the source still serves a restored snapshot rather than live indexing.
    """

    source: str
    indexed_height: int | None
    tip_height: int | None | Unset = UNSET
    lag_blocks: int | None | Unset = UNSET
    as_of_snapshot: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        indexed_height: int | None
        indexed_height = self.indexed_height

        tip_height: int | None | Unset
        if isinstance(self.tip_height, Unset):
            tip_height = UNSET
        else:
            tip_height = self.tip_height

        lag_blocks: int | None | Unset
        if isinstance(self.lag_blocks, Unset):
            lag_blocks = UNSET
        else:
            lag_blocks = self.lag_blocks

        as_of_snapshot = self.as_of_snapshot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "indexed_height": indexed_height,
            }
        )
        if tip_height is not UNSET:
            field_dict["tip_height"] = tip_height
        if lag_blocks is not UNSET:
            field_dict["lag_blocks"] = lag_blocks
        if as_of_snapshot is not UNSET:
            field_dict["as_of_snapshot"] = as_of_snapshot

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        source = d.pop("source")

        def _parse_indexed_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        indexed_height = _parse_indexed_height(d.pop("indexed_height"))

        def _parse_tip_height(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tip_height = _parse_tip_height(d.pop("tip_height", UNSET))

        def _parse_lag_blocks(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lag_blocks = _parse_lag_blocks(d.pop("lag_blocks", UNSET))

        as_of_snapshot = d.pop("as_of_snapshot", UNSET)

        source_freshness = cls(
            source=source,
            indexed_height=indexed_height,
            tip_height=tip_height,
            lag_blocks=lag_blocks,
            as_of_snapshot=as_of_snapshot,
        )

        source_freshness.additional_properties = d
        return source_freshness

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
