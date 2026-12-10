from typing import Literal

GetBlockspaceBlockChain = Literal["btc"]

GET_BLOCKSPACE_BLOCK_CHAIN_VALUES: set[GetBlockspaceBlockChain] = {
    "btc",
}


def check_get_blockspace_block_chain(value: str) -> GetBlockspaceBlockChain:
    if value in GET_BLOCKSPACE_BLOCK_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BLOCKSPACE_BLOCK_CHAIN_VALUES!r}"
    )
