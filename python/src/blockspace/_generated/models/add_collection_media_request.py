from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AddCollectionMediaRequest")


@_attrs_define
class AddCollectionMediaRequest:
    """
    Attributes:
        media_ids (list[str]):
    """

    media_ids: list[str]

    def to_dict(self) -> dict[str, Any]:
        media_ids = self.media_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "media_ids": media_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        media_ids = cast(list[str], d.pop("media_ids"))

        add_collection_media_request = cls(
            media_ids=media_ids,
        )

        return add_collection_media_request
