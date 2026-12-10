from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.residue_transaction import ResidueTransaction
    from ..models.source_freshness import SourceFreshness


T = TypeVar("T", bound="ResidueTransactionPage")


@_attrs_define
class ResidueTransactionPage:
    """
    Attributes:
        as_of_height (int | None): The block height this answer is consistent with.
        freshness (list[SourceFreshness]): One entry per indexer source that fed this answer.
        data (list[ResidueTransaction]):
        next_ (None | str): Path and query of the next page, or null on the last page.
        total (int | None | Unset): Total rows when the upstream knows it cheaply; otherwise null.
    """

    as_of_height: int | None
    freshness: list[SourceFreshness]
    data: list[ResidueTransaction]
    next_: None | str
    total: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        as_of_height: int | None
        as_of_height = self.as_of_height

        freshness = []
        for freshness_item_data in self.freshness:
            freshness_item = freshness_item_data.to_dict()
            freshness.append(freshness_item)

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_: None | str
        next_ = self.next_

        total: int | None | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "as_of_height": as_of_height,
                "freshness": freshness,
                "data": data,
                "next": next_,
            }
        )
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.residue_transaction import ResidueTransaction
        from ..models.source_freshness import SourceFreshness

        d = dict(src_dict)

        def _parse_as_of_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        as_of_height = _parse_as_of_height(d.pop("as_of_height"))

        freshness = []
        _freshness = d.pop("freshness")
        for freshness_item_data in _freshness:
            freshness_item = SourceFreshness.from_dict(freshness_item_data)

            freshness.append(freshness_item)

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ResidueTransaction.from_dict(data_item_data)

            data.append(data_item)

        def _parse_next_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_ = _parse_next_(d.pop("next"))

        def _parse_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        residue_transaction_page = cls(
            as_of_height=as_of_height,
            freshness=freshness,
            data=data,
            next_=next_,
            total=total,
        )

        residue_transaction_page.additional_properties = d
        return residue_transaction_page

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
