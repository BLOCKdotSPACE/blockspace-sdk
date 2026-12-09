from typing import Literal

ListBitmapTransfersChain = Literal["btc"]

LIST_BITMAP_TRANSFERS_CHAIN_VALUES: set[ListBitmapTransfersChain] = {
    "btc",
}


def check_list_bitmap_transfers_chain(value: str) -> ListBitmapTransfersChain:
    if value in LIST_BITMAP_TRANSFERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BITMAP_TRANSFERS_CHAIN_VALUES!r}"
    )
