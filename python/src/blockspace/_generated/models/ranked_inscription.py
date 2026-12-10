from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RankedInscription")


@_attrs_define
class RankedInscription:
    """
    Attributes:
        rank (int):
        height (int):
        tx_index (int):
        inscription_id (str):
        number (int):
        sat (int | None):
        content_type (None | str):
        body_bytes (int):
        kind (str):
        cursed (bool):
        size_class (str):
        a_bytes (float):
        c_bytes (float):
        delegate (None | str | Unset):
        inscriptions_on_sat (int | Unset):
        a_vbytes (float | Unset):
        c_vbytes (float | Unset):
        a_fees_sats (float | Unset): Attributed fee in sats; fractional, because a transaction's fee is shared among the
            tokens it touched.
        tags (list[str] | Unset):
    """

    rank: int
    height: int
    tx_index: int
    inscription_id: str
    number: int
    sat: int | None
    content_type: None | str
    body_bytes: int
    kind: str
    cursed: bool
    size_class: str
    a_bytes: float
    c_bytes: float
    delegate: None | str | Unset = UNSET
    inscriptions_on_sat: int | Unset = UNSET
    a_vbytes: float | Unset = UNSET
    c_vbytes: float | Unset = UNSET
    a_fees_sats: float | Unset = UNSET
    tags: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        height = self.height

        tx_index = self.tx_index

        inscription_id = self.inscription_id

        number = self.number

        sat: int | None
        sat = self.sat

        content_type: None | str
        content_type = self.content_type

        body_bytes = self.body_bytes

        kind = self.kind

        cursed = self.cursed

        size_class = self.size_class

        a_bytes = self.a_bytes

        c_bytes = self.c_bytes

        delegate: None | str | Unset
        if isinstance(self.delegate, Unset):
            delegate = UNSET
        else:
            delegate = self.delegate

        inscriptions_on_sat = self.inscriptions_on_sat

        a_vbytes = self.a_vbytes

        c_vbytes = self.c_vbytes

        a_fees_sats = self.a_fees_sats

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank": rank,
                "height": height,
                "tx_index": tx_index,
                "inscription_id": inscription_id,
                "number": number,
                "sat": sat,
                "content_type": content_type,
                "body_bytes": body_bytes,
                "kind": kind,
                "cursed": cursed,
                "size_class": size_class,
                "a_bytes": a_bytes,
                "c_bytes": c_bytes,
            }
        )
        if delegate is not UNSET:
            field_dict["delegate"] = delegate
        if inscriptions_on_sat is not UNSET:
            field_dict["inscriptions_on_sat"] = inscriptions_on_sat
        if a_vbytes is not UNSET:
            field_dict["a_vbytes"] = a_vbytes
        if c_vbytes is not UNSET:
            field_dict["c_vbytes"] = c_vbytes
        if a_fees_sats is not UNSET:
            field_dict["a_fees_sats"] = a_fees_sats
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rank = d.pop("rank")

        height = d.pop("height")

        tx_index = d.pop("tx_index")

        inscription_id = d.pop("inscription_id")

        number = d.pop("number")

        def _parse_sat(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        sat = _parse_sat(d.pop("sat"))

        def _parse_content_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        content_type = _parse_content_type(d.pop("content_type"))

        body_bytes = d.pop("body_bytes")

        kind = d.pop("kind")

        cursed = d.pop("cursed")

        size_class = d.pop("size_class")

        a_bytes = d.pop("a_bytes")

        c_bytes = d.pop("c_bytes")

        def _parse_delegate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delegate = _parse_delegate(d.pop("delegate", UNSET))

        inscriptions_on_sat = d.pop("inscriptions_on_sat", UNSET)

        a_vbytes = d.pop("a_vbytes", UNSET)

        c_vbytes = d.pop("c_vbytes", UNSET)

        a_fees_sats = d.pop("a_fees_sats", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        ranked_inscription = cls(
            rank=rank,
            height=height,
            tx_index=tx_index,
            inscription_id=inscription_id,
            number=number,
            sat=sat,
            content_type=content_type,
            body_bytes=body_bytes,
            kind=kind,
            cursed=cursed,
            size_class=size_class,
            a_bytes=a_bytes,
            c_bytes=c_bytes,
            delegate=delegate,
            inscriptions_on_sat=inscriptions_on_sat,
            a_vbytes=a_vbytes,
            c_vbytes=c_vbytes,
            a_fees_sats=a_fees_sats,
            tags=tags,
        )

        ranked_inscription.additional_properties = d
        return ranked_inscription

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
