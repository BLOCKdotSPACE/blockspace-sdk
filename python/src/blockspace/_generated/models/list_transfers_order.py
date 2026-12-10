from typing import Literal

ListTransfersOrder = Literal["asc", "desc"]

LIST_TRANSFERS_ORDER_VALUES: set[ListTransfersOrder] = {
    "asc",
    "desc",
}


def check_list_transfers_order(value: str) -> ListTransfersOrder:
    if value in LIST_TRANSFERS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TRANSFERS_ORDER_VALUES!r}"
    )
