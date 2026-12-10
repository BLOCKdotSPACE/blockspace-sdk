from typing import Literal

ListBlocksOrder = Literal["asc", "desc"]

LIST_BLOCKS_ORDER_VALUES: set[ListBlocksOrder] = {
    "asc",
    "desc",
}


def check_list_blocks_order(value: str) -> ListBlocksOrder:
    if value in LIST_BLOCKS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BLOCKS_ORDER_VALUES!r}"
    )
