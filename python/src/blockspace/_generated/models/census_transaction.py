from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.census_transaction_kinds_type_0 import CensusTransactionKindsType0


T = TypeVar("T", bound="CensusTransaction")


@_attrs_define
class CensusTransaction:
    """
    Attributes:
        height (int):
        tx_index (int):
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        size (int):
        vsize (int):
        weight (int):
        fee_sats (int):
        kinds (CensusTransactionKindsType0 | None): Null when the census has no per-transaction breakdown for this
            transaction.
        unexplained (int | None):
    """

    height: int
    tx_index: int
    txid: str
    size: int
    vsize: int
    weight: int
    fee_sats: int
    kinds: CensusTransactionKindsType0 | None
    unexplained: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.census_transaction_kinds_type_0 import CensusTransactionKindsType0

        height = self.height

        tx_index = self.tx_index

        txid = self.txid

        size = self.size

        vsize = self.vsize

        weight = self.weight

        fee_sats = self.fee_sats

        kinds: dict[str, Any] | None
        if isinstance(self.kinds, CensusTransactionKindsType0):
            kinds = self.kinds.to_dict()
        else:
            kinds = self.kinds

        unexplained: int | None
        unexplained = self.unexplained

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "height": height,
                "tx_index": tx_index,
                "txid": txid,
                "size": size,
                "vsize": vsize,
                "weight": weight,
                "fee_sats": fee_sats,
                "kinds": kinds,
                "unexplained": unexplained,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.census_transaction_kinds_type_0 import CensusTransactionKindsType0

        d = dict(src_dict)
        height = d.pop("height")

        tx_index = d.pop("tx_index")

        txid = d.pop("txid")

        size = d.pop("size")

        vsize = d.pop("vsize")

        weight = d.pop("weight")

        fee_sats = d.pop("fee_sats")

        def _parse_kinds(data: object) -> CensusTransactionKindsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kinds_type_0 = CensusTransactionKindsType0.from_dict(data)

                return kinds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CensusTransactionKindsType0 | None, data)

        kinds = _parse_kinds(d.pop("kinds"))

        def _parse_unexplained(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        unexplained = _parse_unexplained(d.pop("unexplained"))

        census_transaction = cls(
            height=height,
            tx_index=tx_index,
            txid=txid,
            size=size,
            vsize=vsize,
            weight=weight,
            fee_sats=fee_sats,
            kinds=kinds,
            unexplained=unexplained,
        )

        census_transaction.additional_properties = d
        return census_transaction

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
