from typing import Literal

ListCensusBlocksChain = Literal["btc"]

LIST_CENSUS_BLOCKS_CHAIN_VALUES: set[ListCensusBlocksChain] = {
    "btc",
}


def check_list_census_blocks_chain(value: str) -> ListCensusBlocksChain:
    if value in LIST_CENSUS_BLOCKS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CENSUS_BLOCKS_CHAIN_VALUES!r}"
    )
