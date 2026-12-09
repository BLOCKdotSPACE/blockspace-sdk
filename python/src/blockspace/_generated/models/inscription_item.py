from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="InscriptionItem")


@_attrs_define
class InscriptionItem:
    """
    Attributes:
        content (str): The inscription body, base64 (standard alphabet, padded). At most 390,000 bytes once decoded
            (`422 content_too_large`).
        content_type (str): MIME type written into the envelope (ord tag 1), e.g. `text/plain;charset=utf-8`,
            `image/webp`. A BRC-20 operation is `text/plain;charset=utf-8` with its JSON as content.
        recipient_address (str): Receives the inscription (reveal output 0). Must be an address of the path's network.
        metaprotocol (str | Unset): Optional ord metaprotocol tag (tag 7).
    """

    content: str
    content_type: str
    recipient_address: str
    metaprotocol: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        content_type = self.content_type

        recipient_address = self.recipient_address

        metaprotocol = self.metaprotocol

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "content_type": content_type,
                "recipient_address": recipient_address,
            }
        )
        if metaprotocol is not UNSET:
            field_dict["metaprotocol"] = metaprotocol

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        content = d.pop("content")

        content_type = d.pop("content_type")

        recipient_address = d.pop("recipient_address")

        metaprotocol = d.pop("metaprotocol", UNSET)

        inscription_item = cls(
            content=content,
            content_type=content_type,
            recipient_address=recipient_address,
            metaprotocol=metaprotocol,
        )

        return inscription_item
