from typing import Literal

ListRuneHoldersChain = Literal["btc"]

LIST_RUNE_HOLDERS_CHAIN_VALUES: set[ListRuneHoldersChain] = {
    "btc",
}


def check_list_rune_holders_chain(value: str) -> ListRuneHoldersChain:
    if value in LIST_RUNE_HOLDERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_RUNE_HOLDERS_CHAIN_VALUES!r}"
    )
