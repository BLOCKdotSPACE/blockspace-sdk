from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.blockspace_block_detail import BlockspaceBlockDetail
    from ..models.source_freshness import SourceFreshness


T = TypeVar("T", bound="BlockspaceBlockDetailRead")


@_attrs_define
class BlockspaceBlockDetailRead:
    """
    Attributes:
        as_of_height (int | None): The block height this answer is consistent with.
        freshness (list[SourceFreshness]): One entry per indexer source that fed this answer.
        data (BlockspaceBlockDetail):
    """

    as_of_height: int | None
    freshness: list[SourceFreshness]
    data: BlockspaceBlockDetail
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        as_of_height: int | None
        as_of_height = self.as_of_height

        freshness = []
        for freshness_item_data in self.freshness:
            freshness_item = freshness_item_data.to_dict()
            freshness.append(freshness_item)

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "as_of_height": as_of_height,
                "freshness": freshness,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.blockspace_block_detail import BlockspaceBlockDetail
        from ..models.source_freshness import SourceFreshness

        d = dict(src_dict)

        def _parse_as_of_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        as_of_height = _parse_as_of_height(d.pop("as_of_height"))

        freshness = []
        _freshness = d.pop("freshness")
        for freshness_item_data in _freshness:
            freshness_item = SourceFreshness.from_dict(freshness_item_data)

            freshness.append(freshness_item)

        data = BlockspaceBlockDetail.from_dict(d.pop("data"))

        blockspace_block_detail_read = cls(
            as_of_height=as_of_height,
            freshness=freshness,
            data=data,
        )

        blockspace_block_detail_read.additional_properties = d
        return blockspace_block_detail_read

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
