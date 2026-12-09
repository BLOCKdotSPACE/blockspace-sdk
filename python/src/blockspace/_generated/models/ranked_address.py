from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RankedAddress")


@_attrs_define
class RankedAddress:
    """
    Attributes:
        rank (int):
        address (None | str): Null for a non-standard script.
        script (str):
        script_hash (str):
        attributed (float):
        tokens (int):
        protocols (list[str]):
        content_bytes (float):
        structure_bytes (float):
        overhead_bytes (float):
    """

    rank: int
    address: None | str
    script: str
    script_hash: str
    attributed: float
    tokens: int
    protocols: list[str]
    content_bytes: float
    structure_bytes: float
    overhead_bytes: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        address: None | str
        address = self.address

        script = self.script

        script_hash = self.script_hash

        attributed = self.attributed

        tokens = self.tokens

        protocols = self.protocols

        content_bytes = self.content_bytes

        structure_bytes = self.structure_bytes

        overhead_bytes = self.overhead_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank": rank,
                "address": address,
                "script": script,
                "script_hash": script_hash,
                "attributed": attributed,
                "tokens": tokens,
                "protocols": protocols,
                "content_bytes": content_bytes,
                "structure_bytes": structure_bytes,
                "overhead_bytes": overhead_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rank = d.pop("rank")

        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))

        script = d.pop("script")

        script_hash = d.pop("script_hash")

        attributed = d.pop("attributed")

        tokens = d.pop("tokens")

        protocols = cast(list[str], d.pop("protocols"))

        content_bytes = d.pop("content_bytes")

        structure_bytes = d.pop("structure_bytes")

        overhead_bytes = d.pop("overhead_bytes")

        ranked_address = cls(
            rank=rank,
            address=address,
            script=script,
            script_hash=script_hash,
            attributed=attributed,
            tokens=tokens,
            protocols=protocols,
            content_bytes=content_bytes,
            structure_bytes=structure_bytes,
            overhead_bytes=overhead_bytes,
        )

        ranked_address.additional_properties = d
        return ranked_address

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
