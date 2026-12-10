from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_key_request_type import (
    CreateKeyRequestType,
    check_create_key_request_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateKeyRequest")


@_attrs_define
class CreateKeyRequest:
    """
    Attributes:
        type_ (CreateKeyRequestType):
        name (str):
        app (str):
        scopes (list[str]):
        allowed_origins (list[str] | Unset): Required (at least one) for a publishable key; refused for a secret key.
        expires_at (datetime.datetime | None | Unset): Optional expiry; null or absent means none.
    """

    type_: CreateKeyRequestType
    name: str
    app: str
    scopes: list[str]
    allowed_origins: list[str] | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        name = self.name

        app = self.app

        scopes = self.scopes

        allowed_origins: list[str] | Unset = UNSET
        if not isinstance(self.allowed_origins, Unset):
            allowed_origins = self.allowed_origins

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "name": name,
                "app": app,
                "scopes": scopes,
            }
        )
        if allowed_origins is not UNSET:
            field_dict["allowed_origins"] = allowed_origins
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = check_create_key_request_type(d.pop("type"))

        name = d.pop("name")

        app = d.pop("app")

        scopes = cast(list[str], d.pop("scopes"))

        allowed_origins = cast(list[str], d.pop("allowed_origins", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        create_key_request = cls(
            type_=type_,
            name=name,
            app=app,
            scopes=scopes,
            allowed_origins=allowed_origins,
            expires_at=expires_at,
        )

        return create_key_request
