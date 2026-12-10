from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BatchStats")


@_attrs_define
class BatchStats:
    """
    Attributes:
        pending (int):
        funded (int):
        committing (int):
        committed (int):
        revealing (int):
        completed (int):
        failed (int):
    """

    pending: int
    funded: int
    committing: int
    committed: int
    revealing: int
    completed: int
    failed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pending = self.pending

        funded = self.funded

        committing = self.committing

        committed = self.committed

        revealing = self.revealing

        completed = self.completed

        failed = self.failed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pending": pending,
                "funded": funded,
                "committing": committing,
                "committed": committed,
                "revealing": revealing,
                "completed": completed,
                "failed": failed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        pending = d.pop("pending")

        funded = d.pop("funded")

        committing = d.pop("committing")

        committed = d.pop("committed")

        revealing = d.pop("revealing")

        completed = d.pop("completed")

        failed = d.pop("failed")

        batch_stats = cls(
            pending=pending,
            funded=funded,
            committing=committing,
            committed=committed,
            revealing=revealing,
            completed=completed,
            failed=failed,
        )

        batch_stats.additional_properties = d
        return batch_stats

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
