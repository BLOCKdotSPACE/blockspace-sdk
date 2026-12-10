from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_event_kind import KeyEventKind, check_key_event_kind

if TYPE_CHECKING:
    from ..models.key_event_detail import KeyEventDetail


T = TypeVar("T", bound="KeyEvent")


@_attrs_define
class KeyEvent:
    """
    Attributes:
        at (datetime.datetime):
        kind (KeyEventKind):
        actor (None | str): Who did it; null for expiry and usage.
        detail (KeyEventDetail): For `usage`: `day`, `requests`, `errors` and requests per capability (`routes`).
    """

    at: datetime.datetime
    kind: KeyEventKind
    actor: None | str
    detail: KeyEventDetail
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        kind: str = self.kind

        actor: None | str
        actor = self.actor

        detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at": at,
                "kind": kind,
                "actor": actor,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.key_event_detail import KeyEventDetail

        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        kind = check_key_event_kind(d.pop("kind"))

        def _parse_actor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor = _parse_actor(d.pop("actor"))

        detail = KeyEventDetail.from_dict(d.pop("detail"))

        key_event = cls(
            at=at,
            kind=kind,
            actor=actor,
            detail=detail,
        )

        key_event.additional_properties = d
        return key_event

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
