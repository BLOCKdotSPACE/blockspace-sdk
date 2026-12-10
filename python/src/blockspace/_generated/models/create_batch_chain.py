from typing import Literal

CreateBatchChain = Literal["btc"]

CREATE_BATCH_CHAIN_VALUES: set[CreateBatchChain] = {
    "btc",
}


def check_create_batch_chain(value: str) -> CreateBatchChain:
    if value in CREATE_BATCH_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_BATCH_CHAIN_VALUES!r}"
    )
