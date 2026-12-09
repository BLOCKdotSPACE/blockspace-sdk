from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="OutpointsRequest")


@_attrs_define
class OutpointsRequest:
    """
    Attributes:
        outpoints (list[str]): `<txid>:<vout>`.
    """

    outpoints: list[str]

    def to_dict(self) -> dict[str, Any]:
        outpoints = self.outpoints

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "outpoints": outpoints,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        outpoints = cast(list[str], d.pop("outpoints"))

        outpoints_request = cls(
            outpoints=outpoints,
        )

        return outpoints_request
