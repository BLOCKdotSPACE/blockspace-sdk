from typing import Literal

ListBitmapsChain = Literal["btc"]

LIST_BITMAPS_CHAIN_VALUES: set[ListBitmapsChain] = {
    "btc",
}


def check_list_bitmaps_chain(value: str) -> ListBitmapsChain:
    if value in LIST_BITMAPS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BITMAPS_CHAIN_VALUES!r}"
    )
