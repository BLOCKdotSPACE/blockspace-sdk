from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.token_alias import TokenAlias


T = TypeVar("T", bound="TokenDetail")


@_attrs_define
class TokenDetail:
    """
    Attributes:
        token_id (int): The books' own token id.
        protocol (str):
        ref (str): Canonical reference: `1:0`, `ordi`, `PEPECASH`, a sat number.
        name (None | str):
        created_height (int | None):
        burned_height (int | None):
        last_height (int | None):
        op_count (int):
        current_supply (float | None):
        a_bytes (float | None):
        a_vbytes (float | None):
        a_fees_sats (float | None): Attributed fee in sats; fractional, because a transaction's fee is shared among the
            tokens it touched.
        b_bytes (float | None):
        b_vbytes (float | None):
        c_bytes (float | None):
        c_vbytes (float | None):
        books_measured (str):
        aliases (list[TokenAlias]):
        rank (int | None | Unset): Rank in the requested ordering, where the route ranks.
        protocol_note (None | str | Unset):
    """

    token_id: int
    protocol: str
    ref: str
    name: None | str
    created_height: int | None
    burned_height: int | None
    last_height: int | None
    op_count: int
    current_supply: float | None
    a_bytes: float | None
    a_vbytes: float | None
    a_fees_sats: float | None
    b_bytes: float | None
    b_vbytes: float | None
    c_bytes: float | None
    c_vbytes: float | None
    books_measured: str
    aliases: list[TokenAlias]
    rank: int | None | Unset = UNSET
    protocol_note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token_id = self.token_id

        protocol = self.protocol

        ref = self.ref

        name: None | str
        name = self.name

        created_height: int | None
        created_height = self.created_height

        burned_height: int | None
        burned_height = self.burned_height

        last_height: int | None
        last_height = self.last_height

        op_count = self.op_count

        current_supply: float | None
        current_supply = self.current_supply

        a_bytes: float | None
        a_bytes = self.a_bytes

        a_vbytes: float | None
        a_vbytes = self.a_vbytes

        a_fees_sats: float | None
        a_fees_sats = self.a_fees_sats

        b_bytes: float | None
        b_bytes = self.b_bytes

        b_vbytes: float | None
        b_vbytes = self.b_vbytes

        c_bytes: float | None
        c_bytes = self.c_bytes

        c_vbytes: float | None
        c_vbytes = self.c_vbytes

        books_measured = self.books_measured

        aliases = []
        for aliases_item_data in self.aliases:
            aliases_item = aliases_item_data.to_dict()
            aliases.append(aliases_item)

        rank: int | None | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        protocol_note: None | str | Unset
        if isinstance(self.protocol_note, Unset):
            protocol_note = UNSET
        else:
            protocol_note = self.protocol_note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token_id": token_id,
                "protocol": protocol,
                "ref": ref,
                "name": name,
                "created_height": created_height,
                "burned_height": burned_height,
                "last_height": last_height,
                "op_count": op_count,
                "current_supply": current_supply,
                "a_bytes": a_bytes,
                "a_vbytes": a_vbytes,
                "a_fees_sats": a_fees_sats,
                "b_bytes": b_bytes,
                "b_vbytes": b_vbytes,
                "c_bytes": c_bytes,
                "c_vbytes": c_vbytes,
                "books_measured": books_measured,
                "aliases": aliases,
            }
        )
        if rank is not UNSET:
            field_dict["rank"] = rank
        if protocol_note is not UNSET:
            field_dict["protocol_note"] = protocol_note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.token_alias import TokenAlias

        d = dict(src_dict)
        token_id = d.pop("token_id")

        protocol = d.pop("protocol")

        ref = d.pop("ref")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_created_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_height = _parse_created_height(d.pop("created_height"))

        def _parse_burned_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        burned_height = _parse_burned_height(d.pop("burned_height"))

        def _parse_last_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_height = _parse_last_height(d.pop("last_height"))

        op_count = d.pop("op_count")

        def _parse_current_supply(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        current_supply = _parse_current_supply(d.pop("current_supply"))

        def _parse_a_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        a_bytes = _parse_a_bytes(d.pop("a_bytes"))

        def _parse_a_vbytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        a_vbytes = _parse_a_vbytes(d.pop("a_vbytes"))

        def _parse_a_fees_sats(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        a_fees_sats = _parse_a_fees_sats(d.pop("a_fees_sats"))

        def _parse_b_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        b_bytes = _parse_b_bytes(d.pop("b_bytes"))

        def _parse_b_vbytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        b_vbytes = _parse_b_vbytes(d.pop("b_vbytes"))

        def _parse_c_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        c_bytes = _parse_c_bytes(d.pop("c_bytes"))

        def _parse_c_vbytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        c_vbytes = _parse_c_vbytes(d.pop("c_vbytes"))

        books_measured = d.pop("books_measured")

        aliases = []
        _aliases = d.pop("aliases")
        for aliases_item_data in _aliases:
            aliases_item = TokenAlias.from_dict(aliases_item_data)

            aliases.append(aliases_item)

        def _parse_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))

        def _parse_protocol_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        protocol_note = _parse_protocol_note(d.pop("protocol_note", UNSET))

        token_detail = cls(
            token_id=token_id,
            protocol=protocol,
            ref=ref,
            name=name,
            created_height=created_height,
            burned_height=burned_height,
            last_height=last_height,
            op_count=op_count,
            current_supply=current_supply,
            a_bytes=a_bytes,
            a_vbytes=a_vbytes,
            a_fees_sats=a_fees_sats,
            b_bytes=b_bytes,
            b_vbytes=b_vbytes,
            c_bytes=c_bytes,
            c_vbytes=c_vbytes,
            books_measured=books_measured,
            aliases=aliases,
            rank=rank,
            protocol_note=protocol_note,
        )

        token_detail.additional_properties = d
        return token_detail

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
