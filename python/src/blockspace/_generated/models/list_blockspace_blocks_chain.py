from typing import Literal

ListBlockspaceBlocksChain = Literal["btc"]

LIST_BLOCKSPACE_BLOCKS_CHAIN_VALUES: set[ListBlockspaceBlocksChain] = {
    "btc",
}


def check_list_blockspace_blocks_chain(value: str) -> ListBlockspaceBlocksChain:
    if value in LIST_BLOCKSPACE_BLOCKS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BLOCKSPACE_BLOCKS_CHAIN_VALUES!r}"
    )
