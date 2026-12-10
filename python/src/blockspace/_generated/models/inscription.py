from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Inscription")


@_attrs_define
class Inscription:
    """
    Attributes:
        inscription_id (str):
        number (int | None):
        source (str):
        created_height (int | None):
        created_txid (None | str):
        parents (list[str]): Parent inscription ids (ord provenance).
    """

    inscription_id: str
    number: int | None
    source: str
    created_height: int | None
    created_txid: None | str
    parents: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        inscription_id = self.inscription_id

        number: int | None
        number = self.number

        source = self.source

        created_height: int | None
        created_height = self.created_height

        created_txid: None | str
        created_txid = self.created_txid

        parents = self.parents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "inscription_id": inscription_id,
                "number": number,
                "source": source,
                "created_height": created_height,
                "created_txid": created_txid,
                "parents": parents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        inscription_id = d.pop("inscription_id")

        def _parse_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        number = _parse_number(d.pop("number"))

        source = d.pop("source")

        def _parse_created_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_height = _parse_created_height(d.pop("created_height"))

        def _parse_created_txid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_txid = _parse_created_txid(d.pop("created_txid"))

        parents = cast(list[str], d.pop("parents"))

        inscription = cls(
            inscription_id=inscription_id,
            number=number,
            source=source,
            created_height=created_height,
            created_txid=created_txid,
            parents=parents,
        )

        inscription.additional_properties = d
        return inscription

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
