from typing import Literal

GetBitmapChain = Literal["btc"]

GET_BITMAP_CHAIN_VALUES: set[GetBitmapChain] = {
    "btc",
}


def check_get_bitmap_chain(value: str) -> GetBitmapChain:
    if value in GET_BITMAP_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BITMAP_CHAIN_VALUES!r}"
    )
