from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.commit_output import CommitOutput


T = TypeVar("T", bound="PsbtCommit")


@_attrs_define
class PsbtCommit:
    """
    Attributes:
        psbt (str): Unsigned commit PSBT (BIP174, version 0), base64.
        txid (str): A transaction id, 64 lowercase hex characters (display byte order).
        vsize (int): Expected vsize once signed.
        fee_sats (int):
        input_sats (int):
        outputs (list[CommitOutput]):
        change_vout (int | None):
        change_sats (int): 0 when the change was below dust and went to the fee.
    """

    psbt: str
    txid: str
    vsize: int
    fee_sats: int
    input_sats: int
    outputs: list[CommitOutput]
    change_vout: int | None
    change_sats: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        psbt = self.psbt

        txid = self.txid

        vsize = self.vsize

        fee_sats = self.fee_sats

        input_sats = self.input_sats

        outputs = []
        for outputs_item_data in self.outputs:
            outputs_item = outputs_item_data.to_dict()
            outputs.append(outputs_item)

        change_vout: int | None
        change_vout = self.change_vout

        change_sats = self.change_sats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "psbt": psbt,
                "txid": txid,
                "vsize": vsize,
                "fee_sats": fee_sats,
                "input_sats": input_sats,
                "outputs": outputs,
                "change_vout": change_vout,
                "change_sats": change_sats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.commit_output import CommitOutput

        d = dict(src_dict)
        psbt = d.pop("psbt")

        txid = d.pop("txid")

        vsize = d.pop("vsize")

        fee_sats = d.pop("fee_sats")

        input_sats = d.pop("input_sats")

        outputs = []
        _outputs = d.pop("outputs")
        for outputs_item_data in _outputs:
            outputs_item = CommitOutput.from_dict(outputs_item_data)

            outputs.append(outputs_item)

        def _parse_change_vout(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        change_vout = _parse_change_vout(d.pop("change_vout"))

        change_sats = d.pop("change_sats")

        psbt_commit = cls(
            psbt=psbt,
            txid=txid,
            vsize=vsize,
            fee_sats=fee_sats,
            input_sats=input_sats,
            outputs=outputs,
            change_vout=change_vout,
            change_sats=change_sats,
        )

        psbt_commit.additional_properties = d
        return psbt_commit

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
