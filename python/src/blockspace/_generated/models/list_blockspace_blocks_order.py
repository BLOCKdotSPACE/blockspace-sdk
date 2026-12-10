from typing import Literal

ListBlockspaceBlocksOrder = Literal["asc", "desc"]

LIST_BLOCKSPACE_BLOCKS_ORDER_VALUES: set[ListBlockspaceBlocksOrder] = {
    "asc",
    "desc",
}


def check_list_blockspace_blocks_order(value: str) -> ListBlockspaceBlocksOrder:
    if value in LIST_BLOCKSPACE_BLOCKS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BLOCKSPACE_BLOCKS_ORDER_VALUES!r}"
    )
