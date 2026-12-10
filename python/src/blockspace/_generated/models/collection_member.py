from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CollectionMember")


@_attrs_define
class CollectionMember:
    """
    Attributes:
        token_id (int):
        protocol (str):
        ref (str):
        a_bytes (float):
        c_bytes (float):
        name (None | str | Unset):
        inscription_id (None | str | Unset):
        number (int | None | Unset):
        content_type (None | str | Unset):
        body_bytes (int | None | Unset):
    """

    token_id: int
    protocol: str
    ref: str
    a_bytes: float
    c_bytes: float
    name: None | str | Unset = UNSET
    inscription_id: None | str | Unset = UNSET
    number: int | None | Unset = UNSET
    content_type: None | str | Unset = UNSET
    body_bytes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_id = self.token_id

        protocol = self.protocol

        ref = self.ref

        a_bytes = self.a_bytes

        c_bytes = self.c_bytes

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        inscription_id: None | str | Unset
        if isinstance(self.inscription_id, Unset):
            inscription_id = UNSET
        else:
            inscription_id = self.inscription_id

        number: int | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        content_type: None | str | Unset
        if isinstance(self.content_type, Unset):
            content_type = UNSET
        else:
            content_type = self.content_type

        body_bytes: int | None | Unset
        if isinstance(self.body_bytes, Unset):
            body_bytes = UNSET
        else:
            body_bytes = self.body_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token_id": token_id,
                "protocol": protocol,
                "ref": ref,
                "a_bytes": a_bytes,
                "c_bytes": c_bytes,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if inscription_id is not UNSET:
            field_dict["inscription_id"] = inscription_id
        if number is not UNSET:
            field_dict["number"] = number
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if body_bytes is not UNSET:
            field_dict["body_bytes"] = body_bytes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        token_id = d.pop("token_id")

        protocol = d.pop("protocol")

        ref = d.pop("ref")

        a_bytes = d.pop("a_bytes")

        c_bytes = d.pop("c_bytes")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_inscription_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inscription_id = _parse_inscription_id(d.pop("inscription_id", UNSET))

        def _parse_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_content_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_type = _parse_content_type(d.pop("content_type", UNSET))

        def _parse_body_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        body_bytes = _parse_body_bytes(d.pop("body_bytes", UNSET))

        collection_member = cls(
            token_id=token_id,
            protocol=protocol,
            ref=ref,
            a_bytes=a_bytes,
            c_bytes=c_bytes,
            name=name,
            inscription_id=inscription_id,
            number=number,
            content_type=content_type,
            body_bytes=body_bytes,
        )

        collection_member.additional_properties = d
        return collection_member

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
