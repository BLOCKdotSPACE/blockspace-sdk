from typing import Literal

GetRuneChain = Literal["btc"]

GET_RUNE_CHAIN_VALUES: set[GetRuneChain] = {
    "btc",
}


def check_get_rune_chain(value: str) -> GetRuneChain:
    if value in GET_RUNE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_RUNE_CHAIN_VALUES!r}"
    )
