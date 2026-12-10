from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.analytics_summary_attributed import AnalyticsSummaryAttributed
    from ..models.analytics_summary_books import AnalyticsSummaryBooks
    from ..models.analytics_summary_chain import AnalyticsSummaryChain


T = TypeVar("T", bound="AnalyticsSummary")


@_attrs_define
class AnalyticsSummary:
    """
    Attributes:
        attribution_frontier (int): Every published figure is bounded by this height.
        derive_height (int):
        chain (AnalyticsSummaryChain):
        attributed (AnalyticsSummaryAttributed):
        books (AnalyticsSummaryBooks): Per book (`a`, `b`, `c`).
    """

    attribution_frontier: int
    derive_height: int
    chain: AnalyticsSummaryChain
    attributed: AnalyticsSummaryAttributed
    books: AnalyticsSummaryBooks
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribution_frontier = self.attribution_frontier

        derive_height = self.derive_height

        chain = self.chain.to_dict()

        attributed = self.attributed.to_dict()

        books = self.books.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attribution_frontier": attribution_frontier,
                "derive_height": derive_height,
                "chain": chain,
                "attributed": attributed,
                "books": books,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analytics_summary_attributed import AnalyticsSummaryAttributed
        from ..models.analytics_summary_books import AnalyticsSummaryBooks
        from ..models.analytics_summary_chain import AnalyticsSummaryChain

        d = dict(src_dict)
        attribution_frontier = d.pop("attribution_frontier")

        derive_height = d.pop("derive_height")

        chain = AnalyticsSummaryChain.from_dict(d.pop("chain"))

        attributed = AnalyticsSummaryAttributed.from_dict(d.pop("attributed"))

        books = AnalyticsSummaryBooks.from_dict(d.pop("books"))

        analytics_summary = cls(
            attribution_frontier=attribution_frontier,
            derive_height=derive_height,
            chain=chain,
            attributed=attributed,
            books=books,
        )

        analytics_summary.additional_properties = d
        return analytics_summary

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
