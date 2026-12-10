from typing import Literal

ListBitmapTransfersOrder = Literal["asc", "desc"]

LIST_BITMAP_TRANSFERS_ORDER_VALUES: set[ListBitmapTransfersOrder] = {
    "asc",
    "desc",
}


def check_list_bitmap_transfers_order(value: str) -> ListBitmapTransfersOrder:
    if value in LIST_BITMAP_TRANSFERS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BITMAP_TRANSFERS_ORDER_VALUES!r}"
    )
