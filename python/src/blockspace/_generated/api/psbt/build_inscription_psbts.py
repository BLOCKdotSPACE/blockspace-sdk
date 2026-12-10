from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.build_inscription_psbts_chain import (
    BuildInscriptionPsbtsChain,
)
from ...models.error import Error
from ...models.network import Network
from ...models.psbt_inscription_plan import PsbtInscriptionPlan
from ...models.psbt_inscription_request import PsbtInscriptionRequest
from ...types import Response


def _get_kwargs(
    chain: BuildInscriptionPsbtsChain,
    network: Network,
    *,
    body: PsbtInscriptionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/{chain}/{network}/psbt/inscriptions".format(
            chain=quote(str(chain), safe=""),
            network=quote(str(network), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PsbtInscriptionPlan | None:
    if response.status_code == 200:
        response_200 = PsbtInscriptionPlan.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PsbtInscriptionPlan]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chain: BuildInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtInscriptionRequest,
) -> Response[Error | PsbtInscriptionPlan]:
    """Build unsigned commit and reveal PSBTs

     Builds one unsigned commit PSBT and one unsigned reveal PSBT per item.
    The platform never generates, holds or returns a private key; the
    caller's wallet signs both. Nothing is stored: the same request builds
    the same PSBTs. Mainnet is allowed (D4): this route is non-custodial.
    Every address in the request must belong to the path's network
    (`422 address_network_mismatch`).

    **Funding inputs must be segwit**: P2WPKH, P2TR (key path) or
    P2SH-P2WPKH with `redeem_script`. Then the commit txid is fixed before
    signing, which is what lets this call return the reveals at the same
    time. Any other input type is `422 unsupported_input_type`.

    **Commit output of item i** is a P2TR output whose internal key is the
    BIP341 unspendable point
    `50929b74c1a04954b78b4b6035e97a5e078a5a0f28ec96d547bfee9ace803ac0`
    (no key path exists) and whose script tree is one leaf, leaf version
    `0xc0`, holding the inscription script:

    ```
    <reveal_public_key> OP_CHECKSIG
    OP_0 OP_IF
      OP_PUSHBYTES_3 "ord"
      OP_PUSHBYTES_1 0x01 <content_type>
      [OP_PUSHBYTES_1 0x07 <metaprotocol>]
      OP_0 <content, in pushes of at most 520 bytes>
    OP_ENDIF
    ```

    Data is pushed with the smallest push opcode for its length
    (`OP_PUSHBYTES_n` up to 75 bytes, then `OP_PUSHDATA1`, then
    `OP_PUSHDATA2`). Tags are written in ascending tag number; no other
    tag (pointer, parent, metadata, delegate) is written. This is the
    encoding of `micro-ordinals` `p2tr_ord_reveal`, which the engine uses.

    **Commit transaction** (version 2, locktime 0): the funding inputs in
    the given order, each with `nSequence` `0xfffffffd` unless `sequence`
    is given; output `i` funds item `i` with `reveal fee i +
    postage_sats`; the last output is change to `funding.change_address`.
    If the change would be below that address type's dust limit (P2TR
    330, P2WPKH 294, P2SH 540, P2PKH 546 sats), it is left out, the fee is
    recomputed without it, and the remainder goes to the fee.

    **Reveal transaction i** (version 2, locktime 0) spends commit output
    `i` (input `nSequence` `0xfffffffd`) through the inscription leaf and
    pays `postage_sats` to the item's `recipient_address` as output 0. The
    inscription id is `<reveal txid>i0`. `postage_sats` must be at least
    the recipient address type's dust limit (`422 postage_below_dust`).

    **Fees.** A fee is `ceil(fee_rate × vsize)` with
    `vsize = ceil(weight / 4)` of the transaction as it will be once
    signed, assuming: a 64-byte Schnorr signature (taproot inputs are
    signed with `SIGHASH_DEFAULT`), and a 72-byte DER signature plus
    sighash byte and a 33-byte key for P2WPKH and P2SH-P2WPKH inputs. A
    wallet that signs smaller pays a slightly higher rate, never a lower
    one.

    **PSBT fields** (BIP174 version 0, BIP371 for taproot):
    - Commit, per input: `PSBT_IN_WITNESS_UTXO`; `PSBT_IN_NON_WITNESS_UTXO`
      from `prev_tx` when given (hardware wallets need it for segwit v0
      inputs); `PSBT_IN_REDEEM_SCRIPT` from `redeem_script`;
      `PSBT_IN_TAP_INTERNAL_KEY` from `tap_internal_key`. A
      `bip32_derivation` becomes `PSBT_IN_TAP_BIP32_DERIVATION` with an
      empty leaf-hash list for a P2TR input, and `PSBT_IN_BIP32_DERIVATION`
      otherwise.
    - Reveal, one input: `PSBT_IN_WITNESS_UTXO` (the commit output) and
      `PSBT_IN_TAP_LEAF_SCRIPT` (control block, inscription script, leaf
      version). With `reveal_key_origin`, also
      `PSBT_IN_TAP_BIP32_DERIVATION` for `reveal_public_key` listing the
      inscription leaf's hash (`leaf_hash`). No
      `PSBT_IN_TAP_INTERNAL_KEY` and no `PSBT_IN_TAP_MERKLE_ROOT`: the
      only way to spend a commit output is the script path, so no wallet
      can sign it in a way that leaves the inscription out.

    **Signing and broadcasting.** Sign the commit with the funding keys
    and each reveal with the key behind `reveal_public_key`
    (`SIGHASH_DEFAULT`), finalize, then send the commit first and its
    reveals after it in one `POST …/broadcast`.

    **A commit without its reveal.** The commit outputs can only be spent
    through the inscription leaf. If a reveal was not broadcast, sign and
    broadcast that reveal PSBT later; there is no other way to recover
    those sats.

    Args:
        chain (BuildInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtInscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PsbtInscriptionPlan]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chain: BuildInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtInscriptionRequest,
) -> Error | PsbtInscriptionPlan | None:
    """Build unsigned commit and reveal PSBTs

     Builds one unsigned commit PSBT and one unsigned reveal PSBT per item.
    The platform never generates, holds or returns a private key; the
    caller's wallet signs both. Nothing is stored: the same request builds
    the same PSBTs. Mainnet is allowed (D4): this route is non-custodial.
    Every address in the request must belong to the path's network
    (`422 address_network_mismatch`).

    **Funding inputs must be segwit**: P2WPKH, P2TR (key path) or
    P2SH-P2WPKH with `redeem_script`. Then the commit txid is fixed before
    signing, which is what lets this call return the reveals at the same
    time. Any other input type is `422 unsupported_input_type`.

    **Commit output of item i** is a P2TR output whose internal key is the
    BIP341 unspendable point
    `50929b74c1a04954b78b4b6035e97a5e078a5a0f28ec96d547bfee9ace803ac0`
    (no key path exists) and whose script tree is one leaf, leaf version
    `0xc0`, holding the inscription script:

    ```
    <reveal_public_key> OP_CHECKSIG
    OP_0 OP_IF
      OP_PUSHBYTES_3 "ord"
      OP_PUSHBYTES_1 0x01 <content_type>
      [OP_PUSHBYTES_1 0x07 <metaprotocol>]
      OP_0 <content, in pushes of at most 520 bytes>
    OP_ENDIF
    ```

    Data is pushed with the smallest push opcode for its length
    (`OP_PUSHBYTES_n` up to 75 bytes, then `OP_PUSHDATA1`, then
    `OP_PUSHDATA2`). Tags are written in ascending tag number; no other
    tag (pointer, parent, metadata, delegate) is written. This is the
    encoding of `micro-ordinals` `p2tr_ord_reveal`, which the engine uses.

    **Commit transaction** (version 2, locktime 0): the funding inputs in
    the given order, each with `nSequence` `0xfffffffd` unless `sequence`
    is given; output `i` funds item `i` with `reveal fee i +
    postage_sats`; the last output is change to `funding.change_address`.
    If the change would be below that address type's dust limit (P2TR
    330, P2WPKH 294, P2SH 540, P2PKH 546 sats), it is left out, the fee is
    recomputed without it, and the remainder goes to the fee.

    **Reveal transaction i** (version 2, locktime 0) spends commit output
    `i` (input `nSequence` `0xfffffffd`) through the inscription leaf and
    pays `postage_sats` to the item's `recipient_address` as output 0. The
    inscription id is `<reveal txid>i0`. `postage_sats` must be at least
    the recipient address type's dust limit (`422 postage_below_dust`).

    **Fees.** A fee is `ceil(fee_rate × vsize)` with
    `vsize = ceil(weight / 4)` of the transaction as it will be once
    signed, assuming: a 64-byte Schnorr signature (taproot inputs are
    signed with `SIGHASH_DEFAULT`), and a 72-byte DER signature plus
    sighash byte and a 33-byte key for P2WPKH and P2SH-P2WPKH inputs. A
    wallet that signs smaller pays a slightly higher rate, never a lower
    one.

    **PSBT fields** (BIP174 version 0, BIP371 for taproot):
    - Commit, per input: `PSBT_IN_WITNESS_UTXO`; `PSBT_IN_NON_WITNESS_UTXO`
      from `prev_tx` when given (hardware wallets need it for segwit v0
      inputs); `PSBT_IN_REDEEM_SCRIPT` from `redeem_script`;
      `PSBT_IN_TAP_INTERNAL_KEY` from `tap_internal_key`. A
      `bip32_derivation` becomes `PSBT_IN_TAP_BIP32_DERIVATION` with an
      empty leaf-hash list for a P2TR input, and `PSBT_IN_BIP32_DERIVATION`
      otherwise.
    - Reveal, one input: `PSBT_IN_WITNESS_UTXO` (the commit output) and
      `PSBT_IN_TAP_LEAF_SCRIPT` (control block, inscription script, leaf
      version). With `reveal_key_origin`, also
      `PSBT_IN_TAP_BIP32_DERIVATION` for `reveal_public_key` listing the
      inscription leaf's hash (`leaf_hash`). No
      `PSBT_IN_TAP_INTERNAL_KEY` and no `PSBT_IN_TAP_MERKLE_ROOT`: the
      only way to spend a commit output is the script path, so no wallet
      can sign it in a way that leaves the inscription out.

    **Signing and broadcasting.** Sign the commit with the funding keys
    and each reveal with the key behind `reveal_public_key`
    (`SIGHASH_DEFAULT`), finalize, then send the commit first and its
    reveals after it in one `POST …/broadcast`.

    **A commit without its reveal.** The commit outputs can only be spent
    through the inscription leaf. If a reveal was not broadcast, sign and
    broadcast that reveal PSBT later; there is no other way to recover
    those sats.

    Args:
        chain (BuildInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtInscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PsbtInscriptionPlan
    """

    return sync_detailed(
        chain=chain,
        network=network,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    chain: BuildInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtInscriptionRequest,
) -> Response[Error | PsbtInscriptionPlan]:
    """Build unsigned commit and reveal PSBTs

     Builds one unsigned commit PSBT and one unsigned reveal PSBT per item.
    The platform never generates, holds or returns a private key; the
    caller's wallet signs both. Nothing is stored: the same request builds
    the same PSBTs. Mainnet is allowed (D4): this route is non-custodial.
    Every address in the request must belong to the path's network
    (`422 address_network_mismatch`).

    **Funding inputs must be segwit**: P2WPKH, P2TR (key path) or
    P2SH-P2WPKH with `redeem_script`. Then the commit txid is fixed before
    signing, which is what lets this call return the reveals at the same
    time. Any other input type is `422 unsupported_input_type`.

    **Commit output of item i** is a P2TR output whose internal key is the
    BIP341 unspendable point
    `50929b74c1a04954b78b4b6035e97a5e078a5a0f28ec96d547bfee9ace803ac0`
    (no key path exists) and whose script tree is one leaf, leaf version
    `0xc0`, holding the inscription script:

    ```
    <reveal_public_key> OP_CHECKSIG
    OP_0 OP_IF
      OP_PUSHBYTES_3 "ord"
      OP_PUSHBYTES_1 0x01 <content_type>
      [OP_PUSHBYTES_1 0x07 <metaprotocol>]
      OP_0 <content, in pushes of at most 520 bytes>
    OP_ENDIF
    ```

    Data is pushed with the smallest push opcode for its length
    (`OP_PUSHBYTES_n` up to 75 bytes, then `OP_PUSHDATA1`, then
    `OP_PUSHDATA2`). Tags are written in ascending tag number; no other
    tag (pointer, parent, metadata, delegate) is written. This is the
    encoding of `micro-ordinals` `p2tr_ord_reveal`, which the engine uses.

    **Commit transaction** (version 2, locktime 0): the funding inputs in
    the given order, each with `nSequence` `0xfffffffd` unless `sequence`
    is given; output `i` funds item `i` with `reveal fee i +
    postage_sats`; the last output is change to `funding.change_address`.
    If the change would be below that address type's dust limit (P2TR
    330, P2WPKH 294, P2SH 540, P2PKH 546 sats), it is left out, the fee is
    recomputed without it, and the remainder goes to the fee.

    **Reveal transaction i** (version 2, locktime 0) spends commit output
    `i` (input `nSequence` `0xfffffffd`) through the inscription leaf and
    pays `postage_sats` to the item's `recipient_address` as output 0. The
    inscription id is `<reveal txid>i0`. `postage_sats` must be at least
    the recipient address type's dust limit (`422 postage_below_dust`).

    **Fees.** A fee is `ceil(fee_rate × vsize)` with
    `vsize = ceil(weight / 4)` of the transaction as it will be once
    signed, assuming: a 64-byte Schnorr signature (taproot inputs are
    signed with `SIGHASH_DEFAULT`), and a 72-byte DER signature plus
    sighash byte and a 33-byte key for P2WPKH and P2SH-P2WPKH inputs. A
    wallet that signs smaller pays a slightly higher rate, never a lower
    one.

    **PSBT fields** (BIP174 version 0, BIP371 for taproot):
    - Commit, per input: `PSBT_IN_WITNESS_UTXO`; `PSBT_IN_NON_WITNESS_UTXO`
      from `prev_tx` when given (hardware wallets need it for segwit v0
      inputs); `PSBT_IN_REDEEM_SCRIPT` from `redeem_script`;
      `PSBT_IN_TAP_INTERNAL_KEY` from `tap_internal_key`. A
      `bip32_derivation` becomes `PSBT_IN_TAP_BIP32_DERIVATION` with an
      empty leaf-hash list for a P2TR input, and `PSBT_IN_BIP32_DERIVATION`
      otherwise.
    - Reveal, one input: `PSBT_IN_WITNESS_UTXO` (the commit output) and
      `PSBT_IN_TAP_LEAF_SCRIPT` (control block, inscription script, leaf
      version). With `reveal_key_origin`, also
      `PSBT_IN_TAP_BIP32_DERIVATION` for `reveal_public_key` listing the
      inscription leaf's hash (`leaf_hash`). No
      `PSBT_IN_TAP_INTERNAL_KEY` and no `PSBT_IN_TAP_MERKLE_ROOT`: the
      only way to spend a commit output is the script path, so no wallet
      can sign it in a way that leaves the inscription out.

    **Signing and broadcasting.** Sign the commit with the funding keys
    and each reveal with the key behind `reveal_public_key`
    (`SIGHASH_DEFAULT`), finalize, then send the commit first and its
    reveals after it in one `POST …/broadcast`.

    **A commit without its reveal.** The commit outputs can only be spent
    through the inscription leaf. If a reveal was not broadcast, sign and
    broadcast that reveal PSBT later; there is no other way to recover
    those sats.

    Args:
        chain (BuildInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtInscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PsbtInscriptionPlan]
    """

    kwargs = _get_kwargs(
        chain=chain,
        network=network,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chain: BuildInscriptionPsbtsChain,
    network: Network,
    *,
    client: AuthenticatedClient,
    body: PsbtInscriptionRequest,
) -> Error | PsbtInscriptionPlan | None:
    """Build unsigned commit and reveal PSBTs

     Builds one unsigned commit PSBT and one unsigned reveal PSBT per item.
    The platform never generates, holds or returns a private key; the
    caller's wallet signs both. Nothing is stored: the same request builds
    the same PSBTs. Mainnet is allowed (D4): this route is non-custodial.
    Every address in the request must belong to the path's network
    (`422 address_network_mismatch`).

    **Funding inputs must be segwit**: P2WPKH, P2TR (key path) or
    P2SH-P2WPKH with `redeem_script`. Then the commit txid is fixed before
    signing, which is what lets this call return the reveals at the same
    time. Any other input type is `422 unsupported_input_type`.

    **Commit output of item i** is a P2TR output whose internal key is the
    BIP341 unspendable point
    `50929b74c1a04954b78b4b6035e97a5e078a5a0f28ec96d547bfee9ace803ac0`
    (no key path exists) and whose script tree is one leaf, leaf version
    `0xc0`, holding the inscription script:

    ```
    <reveal_public_key> OP_CHECKSIG
    OP_0 OP_IF
      OP_PUSHBYTES_3 "ord"
      OP_PUSHBYTES_1 0x01 <content_type>
      [OP_PUSHBYTES_1 0x07 <metaprotocol>]
      OP_0 <content, in pushes of at most 520 bytes>
    OP_ENDIF
    ```

    Data is pushed with the smallest push opcode for its length
    (`OP_PUSHBYTES_n` up to 75 bytes, then `OP_PUSHDATA1`, then
    `OP_PUSHDATA2`). Tags are written in ascending tag number; no other
    tag (pointer, parent, metadata, delegate) is written. This is the
    encoding of `micro-ordinals` `p2tr_ord_reveal`, which the engine uses.

    **Commit transaction** (version 2, locktime 0): the funding inputs in
    the given order, each with `nSequence` `0xfffffffd` unless `sequence`
    is given; output `i` funds item `i` with `reveal fee i +
    postage_sats`; the last output is change to `funding.change_address`.
    If the change would be below that address type's dust limit (P2TR
    330, P2WPKH 294, P2SH 540, P2PKH 546 sats), it is left out, the fee is
    recomputed without it, and the remainder goes to the fee.

    **Reveal transaction i** (version 2, locktime 0) spends commit output
    `i` (input `nSequence` `0xfffffffd`) through the inscription leaf and
    pays `postage_sats` to the item's `recipient_address` as output 0. The
    inscription id is `<reveal txid>i0`. `postage_sats` must be at least
    the recipient address type's dust limit (`422 postage_below_dust`).

    **Fees.** A fee is `ceil(fee_rate × vsize)` with
    `vsize = ceil(weight / 4)` of the transaction as it will be once
    signed, assuming: a 64-byte Schnorr signature (taproot inputs are
    signed with `SIGHASH_DEFAULT`), and a 72-byte DER signature plus
    sighash byte and a 33-byte key for P2WPKH and P2SH-P2WPKH inputs. A
    wallet that signs smaller pays a slightly higher rate, never a lower
    one.

    **PSBT fields** (BIP174 version 0, BIP371 for taproot):
    - Commit, per input: `PSBT_IN_WITNESS_UTXO`; `PSBT_IN_NON_WITNESS_UTXO`
      from `prev_tx` when given (hardware wallets need it for segwit v0
      inputs); `PSBT_IN_REDEEM_SCRIPT` from `redeem_script`;
      `PSBT_IN_TAP_INTERNAL_KEY` from `tap_internal_key`. A
      `bip32_derivation` becomes `PSBT_IN_TAP_BIP32_DERIVATION` with an
      empty leaf-hash list for a P2TR input, and `PSBT_IN_BIP32_DERIVATION`
      otherwise.
    - Reveal, one input: `PSBT_IN_WITNESS_UTXO` (the commit output) and
      `PSBT_IN_TAP_LEAF_SCRIPT` (control block, inscription script, leaf
      version). With `reveal_key_origin`, also
      `PSBT_IN_TAP_BIP32_DERIVATION` for `reveal_public_key` listing the
      inscription leaf's hash (`leaf_hash`). No
      `PSBT_IN_TAP_INTERNAL_KEY` and no `PSBT_IN_TAP_MERKLE_ROOT`: the
      only way to spend a commit output is the script path, so no wallet
      can sign it in a way that leaves the inscription out.

    **Signing and broadcasting.** Sign the commit with the funding keys
    and each reveal with the key behind `reveal_public_key`
    (`SIGHASH_DEFAULT`), finalize, then send the commit first and its
    reveals after it in one `POST …/broadcast`.

    **A commit without its reveal.** The commit outputs can only be spent
    through the inscription leaf. If a reveal was not broadcast, sign and
    broadcast that reveal PSBT later; there is no other way to recover
    those sats.

    Args:
        chain (BuildInscriptionPsbtsChain):
        network (Network): A Bitcoin network.
        body (PsbtInscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PsbtInscriptionPlan
    """

    return (
        await asyncio_detailed(
            chain=chain,
            network=network,
            client=client,
            body=body,
        )
    ).parsed
