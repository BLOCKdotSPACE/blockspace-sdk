from typing import Literal

GetCensusTransactionChain = Literal["btc"]

GET_CENSUS_TRANSACTION_CHAIN_VALUES: set[GetCensusTransactionChain] = {
    "btc",
}


def check_get_census_transaction_chain(value: str) -> GetCensusTransactionChain:
    if value in GET_CENSUS_TRANSACTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CENSUS_TRANSACTION_CHAIN_VALUES!r}"
    )
