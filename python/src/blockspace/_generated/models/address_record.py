from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.address_record_holdings_page_type_0 import (
        AddressRecordHoldingsPageType0,
    )
    from ..models.address_record_protocols_item import AddressRecordProtocolsItem
    from ..models.address_record_ranks_item import AddressRecordRanksItem


T = TypeVar("T", bound="AddressRecord")


@_attrs_define
class AddressRecord:
    """
    Attributes:
        address (None | str):
        script (str):
        script_hash (str):
        tokens (int):
        protocols (list[AddressRecordProtocolsItem]):
        content_bytes (float):
        structure_bytes (float):
        overhead_bytes (float):
        ranks (list[AddressRecordRanksItem]):
        holdings_pending (bool): True while the holdings list is still being computed; retry later for `holdings_page`.
        holdings_page (AddressRecordHoldingsPageType0 | None):
    """

    address: None | str
    script: str
    script_hash: str
    tokens: int
    protocols: list[AddressRecordProtocolsItem]
    content_bytes: float
    structure_bytes: float
    overhead_bytes: float
    ranks: list[AddressRecordRanksItem]
    holdings_pending: bool
    holdings_page: AddressRecordHoldingsPageType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.address_record_holdings_page_type_0 import (
            AddressRecordHoldingsPageType0,
        )

        address: None | str
        address = self.address

        script = self.script

        script_hash = self.script_hash

        tokens = self.tokens

        protocols = []
        for protocols_item_data in self.protocols:
            protocols_item = protocols_item_data.to_dict()
            protocols.append(protocols_item)

        content_bytes = self.content_bytes

        structure_bytes = self.structure_bytes

        overhead_bytes = self.overhead_bytes

        ranks = []
        for ranks_item_data in self.ranks:
            ranks_item = ranks_item_data.to_dict()
            ranks.append(ranks_item)

        holdings_pending = self.holdings_pending

        holdings_page: dict[str, Any] | None
        if isinstance(self.holdings_page, AddressRecordHoldingsPageType0):
            holdings_page = self.holdings_page.to_dict()
        else:
            holdings_page = self.holdings_page

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "script": script,
                "script_hash": script_hash,
                "tokens": tokens,
                "protocols": protocols,
                "content_bytes": content_bytes,
                "structure_bytes": structure_bytes,
                "overhead_bytes": overhead_bytes,
                "ranks": ranks,
                "holdings_pending": holdings_pending,
                "holdings_page": holdings_page,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.address_record_holdings_page_type_0 import (
            AddressRecordHoldingsPageType0,
        )
        from ..models.address_record_protocols_item import AddressRecordProtocolsItem
        from ..models.address_record_ranks_item import AddressRecordRanksItem

        d = dict(src_dict)

        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))

        script = d.pop("script")

        script_hash = d.pop("script_hash")

        tokens = d.pop("tokens")

        protocols = []
        _protocols = d.pop("protocols")
        for protocols_item_data in _protocols:
            protocols_item = AddressRecordProtocolsItem.from_dict(protocols_item_data)

            protocols.append(protocols_item)

        content_bytes = d.pop("content_bytes")

        structure_bytes = d.pop("structure_bytes")

        overhead_bytes = d.pop("overhead_bytes")

        ranks = []
        _ranks = d.pop("ranks")
        for ranks_item_data in _ranks:
            ranks_item = AddressRecordRanksItem.from_dict(ranks_item_data)

            ranks.append(ranks_item)

        holdings_pending = d.pop("holdings_pending")

        def _parse_holdings_page(data: object) -> AddressRecordHoldingsPageType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                holdings_page_type_0 = AddressRecordHoldingsPageType0.from_dict(data)

                return holdings_page_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AddressRecordHoldingsPageType0 | None, data)

        holdings_page = _parse_holdings_page(d.pop("holdings_page"))

        address_record = cls(
            address=address,
            script=script,
            script_hash=script_hash,
            tokens=tokens,
            protocols=protocols,
            content_bytes=content_bytes,
            structure_bytes=structure_bytes,
            overhead_bytes=overhead_bytes,
            ranks=ranks,
            holdings_pending=holdings_pending,
            holdings_page=holdings_page,
        )

        address_record.additional_properties = d
        return address_record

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
