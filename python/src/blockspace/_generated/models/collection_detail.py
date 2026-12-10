from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.collection_detail_members_page import CollectionDetailMembersPage
    from ..models.collection_detail_totals import CollectionDetailTotals


T = TypeVar("T", bound="CollectionDetail")


@_attrs_define
class CollectionDetail:
    """
    Attributes:
        collection_id (int):
        rank (int | None): Rank by attributed bytes; null on getCollection, whose source answer does not rank.
        name (str):
        protocol (str):
        family (None | str): Null on getCollection, whose source answer does not name it.
        kind (str):
        provenance (str): `asserted` (a published list) or `derived` (e.g. parent/child).
        members (int):
        inscriptions (int | None):
        attributed (float | None):
        share (float | None):
        totals (CollectionDetailTotals):
        members_page (CollectionDetailMembersPage):
    """

    collection_id: int
    rank: int | None
    name: str
    protocol: str
    family: None | str
    kind: str
    provenance: str
    members: int
    inscriptions: int | None
    attributed: float | None
    share: float | None
    totals: CollectionDetailTotals
    members_page: CollectionDetailMembersPage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        collection_id = self.collection_id

        rank: int | None
        rank = self.rank

        name = self.name

        protocol = self.protocol

        family: None | str
        family = self.family

        kind = self.kind

        provenance = self.provenance

        members = self.members

        inscriptions: int | None
        inscriptions = self.inscriptions

        attributed: float | None
        attributed = self.attributed

        share: float | None
        share = self.share

        totals = self.totals.to_dict()

        members_page = self.members_page.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "collection_id": collection_id,
                "rank": rank,
                "name": name,
                "protocol": protocol,
                "family": family,
                "kind": kind,
                "provenance": provenance,
                "members": members,
                "inscriptions": inscriptions,
                "attributed": attributed,
                "share": share,
                "totals": totals,
                "members_page": members_page,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.collection_detail_members_page import CollectionDetailMembersPage
        from ..models.collection_detail_totals import CollectionDetailTotals

        d = dict(src_dict)
        collection_id = d.pop("collection_id")

        def _parse_rank(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rank = _parse_rank(d.pop("rank"))

        name = d.pop("name")

        protocol = d.pop("protocol")

        def _parse_family(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        family = _parse_family(d.pop("family"))

        kind = d.pop("kind")

        provenance = d.pop("provenance")

        members = d.pop("members")

        def _parse_inscriptions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        inscriptions = _parse_inscriptions(d.pop("inscriptions"))

        def _parse_attributed(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        attributed = _parse_attributed(d.pop("attributed"))

        def _parse_share(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        share = _parse_share(d.pop("share"))

        totals = CollectionDetailTotals.from_dict(d.pop("totals"))

        members_page = CollectionDetailMembersPage.from_dict(d.pop("members_page"))

        collection_detail = cls(
            collection_id=collection_id,
            rank=rank,
            name=name,
            protocol=protocol,
            family=family,
            kind=kind,
            provenance=provenance,
            members=members,
            inscriptions=inscriptions,
            attributed=attributed,
            share=share,
            totals=totals,
            members_page=members_page,
        )

        collection_detail.additional_properties = d
        return collection_detail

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
