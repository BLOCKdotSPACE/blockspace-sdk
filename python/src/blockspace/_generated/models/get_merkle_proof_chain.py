from typing import Literal

GetMerkleProofChain = Literal["btc"]

GET_MERKLE_PROOF_CHAIN_VALUES: set[GetMerkleProofChain] = {
    "btc",
}


def check_get_merkle_proof_chain(value: str) -> GetMerkleProofChain:
    if value in GET_MERKLE_PROOF_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MERKLE_PROOF_CHAIN_VALUES!r}"
    )
