from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.blockspace_block_detail_kinds import BlockspaceBlockDetailKinds
    from ..models.protocol_bytes import ProtocolBytes
    from ..models.token_bytes import TokenBytes


T = TypeVar("T", bound="BlockspaceBlockDetail")


@_attrs_define
class BlockspaceBlockDetail:
    """
    Attributes:
        height (int):
        block_hash (str):
        time (int):
        n_tx (int):
        total_bytes (int):
        total_vbytes (int):
        total_weight (int):
        total_fees_sats (int):
        claimed_bytes (float | None):
        carriage_bytes (float | None):
        burned_bytes (float | None):
        unclaimed_bytes (float | None):
        a_claimed_bytes (float | None):
        b_claimed_bytes (float | None):
        c_claimed_bytes (float | None):
        protocols (list[ProtocolBytes]):
        top_tokens (list[TokenBytes]):
        kinds (BlockspaceBlockDetailKinds): The census's byte buckets for the block (frame, outpoints, signatures,
            data_payload, …).
    """

    height: int
    block_hash: str
    time: int
    n_tx: int
    total_bytes: int
    total_vbytes: int
    total_weight: int
    total_fees_sats: int
    claimed_bytes: float | None
    carriage_bytes: float | None
    burned_bytes: float | None
    unclaimed_bytes: float | None
    a_claimed_bytes: float | None
    b_claimed_bytes: float | None
    c_claimed_bytes: float | None
    protocols: list[ProtocolBytes]
    top_tokens: list[TokenBytes]
    kinds: BlockspaceBlockDetailKinds
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        block_hash = self.block_hash

        time = self.time

        n_tx = self.n_tx

        total_bytes = self.total_bytes

        total_vbytes = self.total_vbytes

        total_weight = self.total_weight

        total_fees_sats = self.total_fees_sats

        claimed_bytes: float | None
        claimed_bytes = self.claimed_bytes

        carriage_bytes: float | None
        carriage_bytes = self.carriage_bytes

        burned_bytes: float | None
        burned_bytes = self.burned_bytes

        unclaimed_bytes: float | None
        unclaimed_bytes = self.unclaimed_bytes

        a_claimed_bytes: float | None
        a_claimed_bytes = self.a_claimed_bytes

        b_claimed_bytes: float | None
        b_claimed_bytes = self.b_claimed_bytes

        c_claimed_bytes: float | None
        c_claimed_bytes = self.c_claimed_bytes

        protocols = []
        for protocols_item_data in self.protocols:
            protocols_item = protocols_item_data.to_dict()
            protocols.append(protocols_item)

        top_tokens = []
        for top_tokens_item_data in self.top_tokens:
            top_tokens_item = top_tokens_item_data.to_dict()
            top_tokens.append(top_tokens_item)

        kinds = self.kinds.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "block_hash": block_hash,
                "time": time,
                "n_tx": n_tx,
                "total_bytes": total_bytes,
                "total_vbytes": total_vbytes,
                "total_weight": total_weight,
                "total_fees_sats": total_fees_sats,
                "claimed_bytes": claimed_bytes,
                "carriage_bytes": carriage_bytes,
                "burned_bytes": burned_bytes,
                "unclaimed_bytes": unclaimed_bytes,
                "a_claimed_bytes": a_claimed_bytes,
                "b_claimed_bytes": b_claimed_bytes,
                "c_claimed_bytes": c_claimed_bytes,
                "protocols": protocols,
                "top_tokens": top_tokens,
                "kinds": kinds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.blockspace_block_detail_kinds import BlockspaceBlockDetailKinds
        from ..models.protocol_bytes import ProtocolBytes
        from ..models.token_bytes import TokenBytes

        d = dict(src_dict)
        height = d.pop("height")

        block_hash = d.pop("block_hash")

        time = d.pop("time")

        n_tx = d.pop("n_tx")

        total_bytes = d.pop("total_bytes")

        total_vbytes = d.pop("total_vbytes")

        total_weight = d.pop("total_weight")

        total_fees_sats = d.pop("total_fees_sats")

        def _parse_claimed_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        claimed_bytes = _parse_claimed_bytes(d.pop("claimed_bytes"))

        def _parse_carriage_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        carriage_bytes = _parse_carriage_bytes(d.pop("carriage_bytes"))

        def _parse_burned_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        burned_bytes = _parse_burned_bytes(d.pop("burned_bytes"))

        def _parse_unclaimed_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        unclaimed_bytes = _parse_unclaimed_bytes(d.pop("unclaimed_bytes"))

        def _parse_a_claimed_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        a_claimed_bytes = _parse_a_claimed_bytes(d.pop("a_claimed_bytes"))

        def _parse_b_claimed_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        b_claimed_bytes = _parse_b_claimed_bytes(d.pop("b_claimed_bytes"))

        def _parse_c_claimed_bytes(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        c_claimed_bytes = _parse_c_claimed_bytes(d.pop("c_claimed_bytes"))

        protocols = []
        _protocols = d.pop("protocols")
        for protocols_item_data in _protocols:
            protocols_item = ProtocolBytes.from_dict(protocols_item_data)

            protocols.append(protocols_item)

        top_tokens = []
        _top_tokens = d.pop("top_tokens")
        for top_tokens_item_data in _top_tokens:
            top_tokens_item = TokenBytes.from_dict(top_tokens_item_data)

            top_tokens.append(top_tokens_item)

        kinds = BlockspaceBlockDetailKinds.from_dict(d.pop("kinds"))

        blockspace_block_detail = cls(
            height=height,
            block_hash=block_hash,
            time=time,
            n_tx=n_tx,
            total_bytes=total_bytes,
            total_vbytes=total_vbytes,
            total_weight=total_weight,
            total_fees_sats=total_fees_sats,
            claimed_bytes=claimed_bytes,
            carriage_bytes=carriage_bytes,
            burned_bytes=burned_bytes,
            unclaimed_bytes=unclaimed_bytes,
            a_claimed_bytes=a_claimed_bytes,
            b_claimed_bytes=b_claimed_bytes,
            c_claimed_bytes=c_claimed_bytes,
            protocols=protocols,
            top_tokens=top_tokens,
            kinds=kinds,
        )

        blockspace_block_detail.additional_properties = d
        return blockspace_block_detail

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
