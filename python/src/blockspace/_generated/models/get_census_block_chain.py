from typing import Literal

GetCensusBlockChain = Literal["btc"]

GET_CENSUS_BLOCK_CHAIN_VALUES: set[GetCensusBlockChain] = {
    "btc",
}


def check_get_census_block_chain(value: str) -> GetCensusBlockChain:
    if value in GET_CENSUS_BLOCK_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CENSUS_BLOCK_CHAIN_VALUES!r}"
    )
