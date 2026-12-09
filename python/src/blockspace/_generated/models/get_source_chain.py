from typing import Literal

GetSourceChain = Literal["btc"]

GET_SOURCE_CHAIN_VALUES: set[GetSourceChain] = {
    "btc",
}


def check_get_source_chain(value: str) -> GetSourceChain:
    if value in GET_SOURCE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_SOURCE_CHAIN_VALUES!r}"
    )
