from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.source_snapshot_type_0 import SourceSnapshotType0


T = TypeVar("T", bound="Source")


@_attrs_define
class Source:
    """
    Attributes:
        source (str):
        engine (str):
        kind (str): `raw` (indexer state) or `derived`.
        trust (str): `definitional` (the protocol's reference indexer) or a weaker grade.
        hop_count (int):
        upstream_repo (None | str):
        upstream_version (None | str):
        registered_at (datetime.datetime):
        state_present (bool):
        indexed_height (int | None):
        indexed_hash (None | str):
        canonical_hash (None | str):
        tip_height (int | None):
        lag_blocks (int | None):
        hash_matches (bool | None): Whether `indexed_hash` is the canonical block at `indexed_height`; null when
            unknown.
        snapshot (None | SourceSnapshotType0): The snapshot the source was restored from, if any.
    """

    source: str
    engine: str
    kind: str
    trust: str
    hop_count: int
    upstream_repo: None | str
    upstream_version: None | str
    registered_at: datetime.datetime
    state_present: bool
    indexed_height: int | None
    indexed_hash: None | str
    canonical_hash: None | str
    tip_height: int | None
    lag_blocks: int | None
    hash_matches: bool | None
    snapshot: None | SourceSnapshotType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.source_snapshot_type_0 import SourceSnapshotType0

        source = self.source

        engine = self.engine

        kind = self.kind

        trust = self.trust

        hop_count = self.hop_count

        upstream_repo: None | str
        upstream_repo = self.upstream_repo

        upstream_version: None | str
        upstream_version = self.upstream_version

        registered_at = self.registered_at.isoformat()

        state_present = self.state_present

        indexed_height: int | None
        indexed_height = self.indexed_height

        indexed_hash: None | str
        indexed_hash = self.indexed_hash

        canonical_hash: None | str
        canonical_hash = self.canonical_hash

        tip_height: int | None
        tip_height = self.tip_height

        lag_blocks: int | None
        lag_blocks = self.lag_blocks

        hash_matches: bool | None
        hash_matches = self.hash_matches

        snapshot: dict[str, Any] | None
        if isinstance(self.snapshot, SourceSnapshotType0):
            snapshot = self.snapshot.to_dict()
        else:
            snapshot = self.snapshot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "engine": engine,
                "kind": kind,
                "trust": trust,
                "hop_count": hop_count,
                "upstream_repo": upstream_repo,
                "upstream_version": upstream_version,
                "registered_at": registered_at,
                "state_present": state_present,
                "indexed_height": indexed_height,
                "indexed_hash": indexed_hash,
                "canonical_hash": canonical_hash,
                "tip_height": tip_height,
                "lag_blocks": lag_blocks,
                "hash_matches": hash_matches,
                "snapshot": snapshot,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.source_snapshot_type_0 import SourceSnapshotType0

        d = dict(src_dict)
        source = d.pop("source")

        engine = d.pop("engine")

        kind = d.pop("kind")

        trust = d.pop("trust")

        hop_count = d.pop("hop_count")

        def _parse_upstream_repo(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        upstream_repo = _parse_upstream_repo(d.pop("upstream_repo"))

        def _parse_upstream_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        upstream_version = _parse_upstream_version(d.pop("upstream_version"))

        registered_at = datetime.datetime.fromisoformat(d.pop("registered_at"))

        state_present = d.pop("state_present")

        def _parse_indexed_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        indexed_height = _parse_indexed_height(d.pop("indexed_height"))

        def _parse_indexed_hash(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        indexed_hash = _parse_indexed_hash(d.pop("indexed_hash"))

        def _parse_canonical_hash(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        canonical_hash = _parse_canonical_hash(d.pop("canonical_hash"))

        def _parse_tip_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tip_height = _parse_tip_height(d.pop("tip_height"))

        def _parse_lag_blocks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        lag_blocks = _parse_lag_blocks(d.pop("lag_blocks"))

        def _parse_hash_matches(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        hash_matches = _parse_hash_matches(d.pop("hash_matches"))

        def _parse_snapshot(data: object) -> None | SourceSnapshotType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                snapshot_type_0 = SourceSnapshotType0.from_dict(data)

                return snapshot_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SourceSnapshotType0, data)

        snapshot = _parse_snapshot(d.pop("snapshot"))

        source = cls(
            source=source,
            engine=engine,
            kind=kind,
            trust=trust,
            hop_count=hop_count,
            upstream_repo=upstream_repo,
            upstream_version=upstream_version,
            registered_at=registered_at,
            state_present=state_present,
            indexed_height=indexed_height,
            indexed_hash=indexed_hash,
            canonical_hash=canonical_hash,
            tip_height=tip_height,
            lag_blocks=lag_blocks,
            hash_matches=hash_matches,
            snapshot=snapshot,
        )

        source.additional_properties = d
        return source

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
