from typing import Literal

ListBlocksChain = Literal["btc"]

LIST_BLOCKS_CHAIN_VALUES: set[ListBlocksChain] = {
    "btc",
}


def check_list_blocks_chain(value: str) -> ListBlocksChain:
    if value in LIST_BLOCKS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BLOCKS_CHAIN_VALUES!r}"
    )
