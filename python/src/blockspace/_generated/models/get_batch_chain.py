from typing import Literal

GetBatchChain = Literal["btc"]

GET_BATCH_CHAIN_VALUES: set[GetBatchChain] = {
    "btc",
}


def check_get_batch_chain(value: str) -> GetBatchChain:
    if value in GET_BATCH_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BATCH_CHAIN_VALUES!r}"
    )
