from typing import Literal

ListRunesChain = Literal["btc"]

LIST_RUNES_CHAIN_VALUES: set[ListRunesChain] = {
    "btc",
}


def check_list_runes_chain(value: str) -> ListRunesChain:
    if value in LIST_RUNES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_RUNES_CHAIN_VALUES!r}"
    )
