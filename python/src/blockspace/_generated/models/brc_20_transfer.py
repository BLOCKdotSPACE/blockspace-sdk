from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.brc_20_transfer_operation import (
    Brc20TransferOperation,
    check_brc_20_transfer_operation,
)

T = TypeVar("T", bound="Brc20Transfer")


@_attrs_define
class Brc20Transfer:
    """
    Attributes:
        event_id (int):
        block_height (int):
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        event_type (str): `deploy-inscribe`, `mint-inscribe`, `transfer-inscribe`, `transfer-transfer`.
        operation (Brc20TransferOperation): `deploy`, `mint` and `transfer_inscribe` (inscribing a transfer) are
            the inscribe events. A sent transfer inscription is, as the indexer
            decides it: `transfer` (to an address), `fee` (spent as fee: the
            amount returns to the sender, so it is not a debit, and `to_*` are
            null), `burn` (to a bare OP_RETURN) or `prog_deposit` (to the
            BRC20PROG OP_RETURN; a burn before the brc20-prog activation).
        inscription_id (str):
        inscription_number (int):
        tick (str):
        original_tick (str):
        from_address (None | str):
        from_pkscript (None | str):
        to_address (None | str):
        to_pkscript (None | str):
        amount (None | str):
        old_satpoint (None | str):
        new_satpoint (None | str):
    """

    event_id: int
    block_height: int
    txid: str
    event_type: str
    operation: Brc20TransferOperation
    inscription_id: str
    inscription_number: int
    tick: str
    original_tick: str
    from_address: None | str
    from_pkscript: None | str
    to_address: None | str
    to_pkscript: None | str
    amount: None | str
    old_satpoint: None | str
    new_satpoint: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_id = self.event_id

        block_height = self.block_height

        txid = self.txid

        event_type = self.event_type

        operation: str = self.operation

        inscription_id = self.inscription_id

        inscription_number = self.inscription_number

        tick = self.tick

        original_tick = self.original_tick

        from_address: None | str
        from_address = self.from_address

        from_pkscript: None | str
        from_pkscript = self.from_pkscript

        to_address: None | str
        to_address = self.to_address

        to_pkscript: None | str
        to_pkscript = self.to_pkscript

        amount: None | str
        amount = self.amount

        old_satpoint: None | str
        old_satpoint = self.old_satpoint

        new_satpoint: None | str
        new_satpoint = self.new_satpoint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_id": event_id,
                "block_height": block_height,
                "txid": txid,
                "event_type": event_type,
                "operation": operation,
                "inscription_id": inscription_id,
                "inscription_number": inscription_number,
                "tick": tick,
                "original_tick": original_tick,
                "from_address": from_address,
                "from_pkscript": from_pkscript,
                "to_address": to_address,
                "to_pkscript": to_pkscript,
                "amount": amount,
                "old_satpoint": old_satpoint,
                "new_satpoint": new_satpoint,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        event_id = d.pop("event_id")

        block_height = d.pop("block_height")

        txid = d.pop("txid")

        event_type = d.pop("event_type")

        operation = check_brc_20_transfer_operation(d.pop("operation"))

        inscription_id = d.pop("inscription_id")

        inscription_number = d.pop("inscription_number")

        tick = d.pop("tick")

        original_tick = d.pop("original_tick")

        def _parse_from_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_address = _parse_from_address(d.pop("from_address"))

        def _parse_from_pkscript(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_pkscript = _parse_from_pkscript(d.pop("from_pkscript"))

        def _parse_to_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        to_address = _parse_to_address(d.pop("to_address"))

        def _parse_to_pkscript(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        to_pkscript = _parse_to_pkscript(d.pop("to_pkscript"))

        def _parse_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_old_satpoint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        old_satpoint = _parse_old_satpoint(d.pop("old_satpoint"))

        def _parse_new_satpoint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_satpoint = _parse_new_satpoint(d.pop("new_satpoint"))

        brc_20_transfer = cls(
            event_id=event_id,
            block_height=block_height,
            txid=txid,
            event_type=event_type,
            operation=operation,
            inscription_id=inscription_id,
            inscription_number=inscription_number,
            tick=tick,
            original_tick=original_tick,
            from_address=from_address,
            from_pkscript=from_pkscript,
            to_address=to_address,
            to_pkscript=to_pkscript,
            amount=amount,
            old_satpoint=old_satpoint,
            new_satpoint=new_satpoint,
        )

        brc_20_transfer.additional_properties = d
        return brc_20_transfer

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
