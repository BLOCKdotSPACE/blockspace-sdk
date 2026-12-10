from typing import Literal

GetBlockChain = Literal["btc"]

GET_BLOCK_CHAIN_VALUES: set[GetBlockChain] = {
    "btc",
}


def check_get_block_chain(value: str) -> GetBlockChain:
    if value in GET_BLOCK_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BLOCK_CHAIN_VALUES!r}"
    )
