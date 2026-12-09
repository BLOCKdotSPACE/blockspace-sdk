from typing import Literal

EstimateInscriptionPsbtsChain = Literal["btc"]

ESTIMATE_INSCRIPTION_PSBTS_CHAIN_VALUES: set[EstimateInscriptionPsbtsChain] = {
    "btc",
}


def check_estimate_inscription_psbts_chain(value: str) -> EstimateInscriptionPsbtsChain:
    if value in ESTIMATE_INSCRIPTION_PSBTS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ESTIMATE_INSCRIPTION_PSBTS_CHAIN_VALUES!r}"
    )
