from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_item import MediaItem


T = TypeVar("T", bound="MediaCollection")


@_attrs_define
class MediaCollection:
    """
    Attributes:
        id (str):
        name (str):
        description (None | str):
        item_count (int):
        created_at (datetime.datetime):
        media (list[MediaItem] | Unset): Present on `getMediaCollection`.
    """

    id: str
    name: str
    description: None | str
    item_count: int
    created_at: datetime.datetime
    media: list[MediaItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description: None | str
        description = self.description

        item_count = self.item_count

        created_at = self.created_at.isoformat()

        media: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.media, Unset):
            media = []
            for media_item_data in self.media:
                media_item = media_item_data.to_dict()
                media.append(media_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "item_count": item_count,
                "created_at": created_at,
            }
        )
        if media is not UNSET:
            field_dict["media"] = media

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.media_item import MediaItem

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        item_count = d.pop("item_count")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _media = d.pop("media", UNSET)
        media: list[MediaItem] | Unset = UNSET
        if _media is not UNSET:
            media = []
            for media_item_data in _media:
                media_item = MediaItem.from_dict(media_item_data)

                media.append(media_item)

        media_collection = cls(
            id=id,
            name=name,
            description=description,
            item_count=item_count,
            created_at=created_at,
            media=media,
        )

        media_collection.additional_properties = d
        return media_collection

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
