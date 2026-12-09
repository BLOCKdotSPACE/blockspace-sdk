from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.frontier_cursors_item import FrontierCursorsItem


T = TypeVar("T", bound="Frontier")


@_attrs_define
class Frontier:
    """
    Attributes:
        census_height (int): T1: blocks whose bytes are counted.
        claims_height (int): T2: blocks whose token claims are catalogued.
        books_height (int): T3: blocks the books are written to.
        attribution_partial_to (int | None):
        cursors (list[FrontierCursorsItem]): Every pass and adapter cursor.
        chain_tip (int | None | Unset):
    """

    census_height: int
    claims_height: int
    books_height: int
    attribution_partial_to: int | None
    cursors: list[FrontierCursorsItem]
    chain_tip: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        census_height = self.census_height

        claims_height = self.claims_height

        books_height = self.books_height

        attribution_partial_to: int | None
        attribution_partial_to = self.attribution_partial_to

        cursors = []
        for cursors_item_data in self.cursors:
            cursors_item = cursors_item_data.to_dict()
            cursors.append(cursors_item)

        chain_tip: int | None | Unset
        if isinstance(self.chain_tip, Unset):
            chain_tip = UNSET
        else:
            chain_tip = self.chain_tip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "census_height": census_height,
                "claims_height": claims_height,
                "books_height": books_height,
                "attribution_partial_to": attribution_partial_to,
                "cursors": cursors,
            }
        )
        if chain_tip is not UNSET:
            field_dict["chain_tip"] = chain_tip

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.frontier_cursors_item import FrontierCursorsItem

        d = dict(src_dict)
        census_height = d.pop("census_height")

        claims_height = d.pop("claims_height")

        books_height = d.pop("books_height")

        def _parse_attribution_partial_to(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        attribution_partial_to = _parse_attribution_partial_to(
            d.pop("attribution_partial_to")
        )

        cursors = []
        _cursors = d.pop("cursors")
        for cursors_item_data in _cursors:
            cursors_item = FrontierCursorsItem.from_dict(cursors_item_data)

            cursors.append(cursors_item)

        def _parse_chain_tip(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        chain_tip = _parse_chain_tip(d.pop("chain_tip", UNSET))

        frontier = cls(
            census_height=census_height,
            claims_height=claims_height,
            books_height=books_height,
            attribution_partial_to=attribution_partial_to,
            cursors=cursors,
            chain_tip=chain_tip,
        )

        frontier.additional_properties = d
        return frontier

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
