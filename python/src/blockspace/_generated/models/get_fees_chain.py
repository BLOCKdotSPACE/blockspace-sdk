from typing import Literal

GetFeesChain = Literal["btc"]

GET_FEES_CHAIN_VALUES: set[GetFeesChain] = {
    "btc",
}


def check_get_fees_chain(value: str) -> GetFeesChain:
    if value in GET_FEES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_FEES_CHAIN_VALUES!r}"
    )
