from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Transfer")


@_attrs_define
class Transfer:
    """
    Attributes:
        protocol (str):
        asset_id (str):
        source (str):
        block_height (int):
        tx_index (int):
        event_index (int):
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        operation (str): `mint`, `transfer`, `burn`, `etch`, `inscribe`, … (protocol-specific).
        from_address (None | str):
        to_address (None | str):
        amount (None | str):
        outpoint (None | str):
        satpoint (None | str):
        value_sats (int | None):
    """

    protocol: str
    asset_id: str
    source: str
    block_height: int
    tx_index: int
    event_index: int
    txid: str
    operation: str
    from_address: None | str
    to_address: None | str
    amount: None | str
    outpoint: None | str
    satpoint: None | str
    value_sats: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocol = self.protocol

        asset_id = self.asset_id

        source = self.source

        block_height = self.block_height

        tx_index = self.tx_index

        event_index = self.event_index

        txid = self.txid

        operation = self.operation

        from_address: None | str
        from_address = self.from_address

        to_address: None | str
        to_address = self.to_address

        amount: None | str
        amount = self.amount

        outpoint: None | str
        outpoint = self.outpoint

        satpoint: None | str
        satpoint = self.satpoint

        value_sats: int | None
        value_sats = self.value_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "protocol": protocol,
                "asset_id": asset_id,
                "source": source,
                "block_height": block_height,
                "tx_index": tx_index,
                "event_index": event_index,
                "txid": txid,
                "operation": operation,
                "from_address": from_address,
                "to_address": to_address,
                "amount": amount,
                "outpoint": outpoint,
                "satpoint": satpoint,
                "value_sats": value_sats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        protocol = d.pop("protocol")

        asset_id = d.pop("asset_id")

        source = d.pop("source")

        block_height = d.pop("block_height")

        tx_index = d.pop("tx_index")

        event_index = d.pop("event_index")

        txid = d.pop("txid")

        operation = d.pop("operation")

        def _parse_from_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_address = _parse_from_address(d.pop("from_address"))

        def _parse_to_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        to_address = _parse_to_address(d.pop("to_address"))

        def _parse_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_outpoint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outpoint = _parse_outpoint(d.pop("outpoint"))

        def _parse_satpoint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        satpoint = _parse_satpoint(d.pop("satpoint"))

        def _parse_value_sats(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        value_sats = _parse_value_sats(d.pop("value_sats"))

        transfer = cls(
            protocol=protocol,
            asset_id=asset_id,
            source=source,
            block_height=block_height,
            tx_index=tx_index,
            event_index=event_index,
            txid=txid,
            operation=operation,
            from_address=from_address,
            to_address=to_address,
            amount=amount,
            outpoint=outpoint,
            satpoint=satpoint,
            value_sats=value_sats,
        )

        transfer.additional_properties = d
        return transfer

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
