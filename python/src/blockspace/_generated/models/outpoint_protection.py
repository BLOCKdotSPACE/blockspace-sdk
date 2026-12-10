from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OutpointProtection")


@_attrs_define
class OutpointProtection:
    """
    Attributes:
        outpoint (str):
        indexed (bool): True when the answer is definite. False means unknown: do not spend the output.
        spent (bool | None):
        inscriptions (int | None): Inscriptions on the output.
        runes (int | None): Rune balances on the output.
    """

    outpoint: str
    indexed: bool
    spent: bool | None
    inscriptions: int | None
    runes: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outpoint = self.outpoint

        indexed = self.indexed

        spent: bool | None
        spent = self.spent

        inscriptions: int | None
        inscriptions = self.inscriptions

        runes: int | None
        runes = self.runes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outpoint": outpoint,
                "indexed": indexed,
                "spent": spent,
                "inscriptions": inscriptions,
                "runes": runes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        outpoint = d.pop("outpoint")

        indexed = d.pop("indexed")

        def _parse_spent(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        spent = _parse_spent(d.pop("spent"))

        def _parse_inscriptions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        inscriptions = _parse_inscriptions(d.pop("inscriptions"))

        def _parse_runes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        runes = _parse_runes(d.pop("runes"))

        outpoint_protection = cls(
            outpoint=outpoint,
            indexed=indexed,
            spent=spent,
            inscriptions=inscriptions,
            runes=runes,
        )

        outpoint_protection.additional_properties = d
        return outpoint_protection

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
