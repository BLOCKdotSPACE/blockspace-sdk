from typing import Literal

LookupCensusChain = Literal["btc"]

LOOKUP_CENSUS_CHAIN_VALUES: set[LookupCensusChain] = {
    "btc",
}


def check_lookup_census_chain(value: str) -> LookupCensusChain:
    if value in LOOKUP_CENSUS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LOOKUP_CENSUS_CHAIN_VALUES!r}"
    )
