from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UploadMediaRequest")


@_attrs_define
class UploadMediaRequest:
    """
    Attributes:
        filename (str):
        content_type (str):
        content (str):
        tags (list[str] | Unset):
    """

    filename: str
    content_type: str
    content: str
    tags: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        content_type = self.content_type

        content = self.content

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "filename": filename,
                "content_type": content_type,
                "content": content,
            }
        )
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        filename = d.pop("filename")

        content_type = d.pop("content_type")

        content = d.pop("content")

        tags = cast(list[str], d.pop("tags", UNSET))

        upload_media_request = cls(
            filename=filename,
            content_type=content_type,
            content=content,
            tags=tags,
        )

        return upload_media_request
