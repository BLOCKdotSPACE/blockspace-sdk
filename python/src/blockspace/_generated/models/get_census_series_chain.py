from typing import Literal

GetCensusSeriesChain = Literal["btc"]

GET_CENSUS_SERIES_CHAIN_VALUES: set[GetCensusSeriesChain] = {
    "btc",
}


def check_get_census_series_chain(value: str) -> GetCensusSeriesChain:
    if value in GET_CENSUS_SERIES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CENSUS_SERIES_CHAIN_VALUES!r}"
    )
