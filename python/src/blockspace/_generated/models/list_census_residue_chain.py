from typing import Literal

ListCensusResidueChain = Literal["btc"]

LIST_CENSUS_RESIDUE_CHAIN_VALUES: set[ListCensusResidueChain] = {
    "btc",
}


def check_list_census_residue_chain(value: str) -> ListCensusResidueChain:
    if value in LIST_CENSUS_RESIDUE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CENSUS_RESIDUE_CHAIN_VALUES!r}"
    )
