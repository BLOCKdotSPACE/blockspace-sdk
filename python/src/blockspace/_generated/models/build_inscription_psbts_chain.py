from typing import Literal

BuildInscriptionPsbtsChain = Literal["btc"]

BUILD_INSCRIPTION_PSBTS_CHAIN_VALUES: set[BuildInscriptionPsbtsChain] = {
    "btc",
}


def check_build_inscription_psbts_chain(value: str) -> BuildInscriptionPsbtsChain:
    if value in BUILD_INSCRIPTION_PSBTS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BUILD_INSCRIPTION_PSBTS_CHAIN_VALUES!r}"
    )
