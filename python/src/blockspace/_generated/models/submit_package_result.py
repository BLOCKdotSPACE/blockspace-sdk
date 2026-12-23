from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.submit_package_result_results_item import (
        SubmitPackageResultResultsItem,
    )


T = TypeVar("T", bound="SubmitPackageResult")


@_attrs_define
class SubmitPackageResult:
    """
    Attributes:
        results (list[SubmitPackageResultResultsItem]):
        replaced_transactions (list[str]): Transactions the package replaced in the mempool.
    """

    results: list[SubmitPackageResultResultsItem]
    replaced_transactions: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        replaced_transactions = self.replaced_transactions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "results": results,
                "replaced_transactions": replaced_transactions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.submit_package_result_results_item import (
            SubmitPackageResultResultsItem,
        )

        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = SubmitPackageResultResultsItem.from_dict(results_item_data)

            results.append(results_item)

        replaced_transactions = cast(list[str], d.pop("replaced_transactions"))

        submit_package_result = cls(
            results=results,
            replaced_transactions=replaced_transactions,
        )

        submit_package_result.additional_properties = d
        return submit_package_result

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
