from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inscription_item import InscriptionItem
    from ..models.key_origin import KeyOrigin
    from ..models.psbt_inscription_request_funding import PsbtInscriptionRequestFunding


T = TypeVar("T", bound="PsbtInscriptionRequest")


@_attrs_define
class PsbtInscriptionRequest:
    """
    Attributes:
        items (list[InscriptionItem]):
        fee_rate (float): Fee rate in sat/vB, used for the commit and every reveal.
        reveal_public_key (str): A 32-byte x-only (BIP340) public key, lowercase hex.
        funding (PsbtInscriptionRequestFunding):
        postage_sats (int | Unset): Value of each reveal's inscription output, in sats. Absent means 546. Must be at
            least the recipient address type's dust limit (P2TR 330, P2WPKH 294, P2SH 540, P2PKH 546).
        reveal_key_origin (KeyOrigin | Unset): Where `reveal_public_key` comes from in the signer's HD wallet. Written
            into the reveal PSBTs' PSBT_IN_TAP_BIP32_DERIVATION, which hardware and HD wallets need to find the key.
    """

    items: list[InscriptionItem]
    fee_rate: float
    reveal_public_key: str
    funding: PsbtInscriptionRequestFunding
    postage_sats: int | Unset = UNSET
    reveal_key_origin: KeyOrigin | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        fee_rate = self.fee_rate

        reveal_public_key = self.reveal_public_key

        funding = self.funding.to_dict()

        postage_sats = self.postage_sats

        reveal_key_origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reveal_key_origin, Unset):
            reveal_key_origin = self.reveal_key_origin.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "fee_rate": fee_rate,
                "reveal_public_key": reveal_public_key,
                "funding": funding,
            }
        )
        if postage_sats is not UNSET:
            field_dict["postage_sats"] = postage_sats
        if reveal_key_origin is not UNSET:
            field_dict["reveal_key_origin"] = reveal_key_origin

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inscription_item import InscriptionItem
        from ..models.key_origin import KeyOrigin
        from ..models.psbt_inscription_request_funding import (
            PsbtInscriptionRequestFunding,
        )

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = InscriptionItem.from_dict(items_item_data)

            items.append(items_item)

        fee_rate = d.pop("fee_rate")

        reveal_public_key = d.pop("reveal_public_key")

        funding = PsbtInscriptionRequestFunding.from_dict(d.pop("funding"))

        postage_sats = d.pop("postage_sats", UNSET)

        _reveal_key_origin = d.pop("reveal_key_origin", UNSET)
        reveal_key_origin: KeyOrigin | Unset
        if isinstance(_reveal_key_origin, Unset):
            reveal_key_origin = UNSET
        else:
            reveal_key_origin = KeyOrigin.from_dict(_reveal_key_origin)

        psbt_inscription_request = cls(
            items=items,
            fee_rate=fee_rate,
            reveal_public_key=reveal_public_key,
            funding=funding,
            postage_sats=postage_sats,
            reveal_key_origin=reveal_key_origin,
        )

        return psbt_inscription_request
