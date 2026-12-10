from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RankedSat")


@_attrs_define
class RankedSat:
    """
    Attributes:
        rank (int):
        sat (str): Sat number, as a string.
        token_id (int):
        attributed (float):
        a_bytes (float):
        b_bytes (float):
        c_bytes (float):
        op_count (int):
        inscriptions (int):
        created_height (int | None):
        last_height (int | None):
        sources (list[str] | Unset):
    """

    rank: int
    sat: str
    token_id: int
    attributed: float
    a_bytes: float
    b_bytes: float
    c_bytes: float
    op_count: int
    inscriptions: int
    created_height: int | None
    last_height: int | None
    sources: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        sat = self.sat

        token_id = self.token_id

        attributed = self.attributed

        a_bytes = self.a_bytes

        b_bytes = self.b_bytes

        c_bytes = self.c_bytes

        op_count = self.op_count

        inscriptions = self.inscriptions

        created_height: int | None
        created_height = self.created_height

        last_height: int | None
        last_height = self.last_height

        sources: list[str] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = self.sources

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank": rank,
                "sat": sat,
                "token_id": token_id,
                "attributed": attributed,
                "a_bytes": a_bytes,
                "b_bytes": b_bytes,
                "c_bytes": c_bytes,
                "op_count": op_count,
                "inscriptions": inscriptions,
                "created_height": created_height,
                "last_height": last_height,
            }
        )
        if sources is not UNSET:
            field_dict["sources"] = sources

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rank = d.pop("rank")

        sat = d.pop("sat")

        token_id = d.pop("token_id")

        attributed = d.pop("attributed")

        a_bytes = d.pop("a_bytes")

        b_bytes = d.pop("b_bytes")

        c_bytes = d.pop("c_bytes")

        op_count = d.pop("op_count")

        inscriptions = d.pop("inscriptions")

        def _parse_created_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_height = _parse_created_height(d.pop("created_height"))

        def _parse_last_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_height = _parse_last_height(d.pop("last_height"))

        sources = cast(list[str], d.pop("sources", UNSET))

        ranked_sat = cls(
            rank=rank,
            sat=sat,
            token_id=token_id,
            attributed=attributed,
            a_bytes=a_bytes,
            b_bytes=b_bytes,
            c_bytes=c_bytes,
            op_count=op_count,
            inscriptions=inscriptions,
            created_height=created_height,
            last_height=last_height,
            sources=sources,
        )

        ranked_sat.additional_properties = d
        return ranked_sat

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
