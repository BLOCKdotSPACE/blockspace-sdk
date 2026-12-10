from typing import Literal

GetBlockHeaderChain = Literal["btc"]

GET_BLOCK_HEADER_CHAIN_VALUES: set[GetBlockHeaderChain] = {
    "btc",
}


def check_get_block_header_chain(value: str) -> GetBlockHeaderChain:
    if value in GET_BLOCK_HEADER_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BLOCK_HEADER_CHAIN_VALUES!r}"
    )
