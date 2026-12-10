from typing import Literal

ListBatchesChain = Literal["btc"]

LIST_BATCHES_CHAIN_VALUES: set[ListBatchesChain] = {
    "btc",
}


def check_list_batches_chain(value: str) -> ListBatchesChain:
    if value in LIST_BATCHES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BATCHES_CHAIN_VALUES!r}"
    )
