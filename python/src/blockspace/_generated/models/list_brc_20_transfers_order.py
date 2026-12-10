from typing import Literal

ListBrc20TransfersOrder = Literal["asc", "desc"]

LIST_BRC_20_TRANSFERS_ORDER_VALUES: set[ListBrc20TransfersOrder] = {
    "asc",
    "desc",
}


def check_list_brc_20_transfers_order(value: str) -> ListBrc20TransfersOrder:
    if value in LIST_BRC_20_TRANSFERS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BRC_20_TRANSFERS_ORDER_VALUES!r}"
    )
