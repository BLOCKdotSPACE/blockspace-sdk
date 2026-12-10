from typing import Literal

GetInscriptionChain = Literal["btc"]

GET_INSCRIPTION_CHAIN_VALUES: set[GetInscriptionChain] = {
    "btc",
}


def check_get_inscription_chain(value: str) -> GetInscriptionChain:
    if value in GET_INSCRIPTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_INSCRIPTION_CHAIN_VALUES!r}"
    )
