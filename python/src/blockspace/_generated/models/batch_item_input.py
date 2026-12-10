from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BatchItemInput")


@_attrs_define
class BatchItemInput:
    """
    Attributes:
        recipient_address (str): Receives the inscription; an address of the path's network.
        content (str | Unset): Inline content, base64. Exactly one of `content` or `media_id`.
        content_type (str | Unset): MIME type; detected from the content when absent.
        media_id (str | Unset): A media item from `…/inscribe/media` instead of inline content. Refused with a wallet
            token.
    """

    recipient_address: str
    content: str | Unset = UNSET
    content_type: str | Unset = UNSET
    media_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        recipient_address = self.recipient_address

        content = self.content

        content_type = self.content_type

        media_id = self.media_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recipient_address": recipient_address,
            }
        )
        if content is not UNSET:
            field_dict["content"] = content
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if media_id is not UNSET:
            field_dict["media_id"] = media_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        recipient_address = d.pop("recipient_address")

        content = d.pop("content", UNSET)

        content_type = d.pop("content_type", UNSET)

        media_id = d.pop("media_id", UNSET)

        batch_item_input = cls(
            recipient_address=recipient_address,
            content=content,
            content_type=content_type,
            media_id=media_id,
        )

        return batch_item_input
