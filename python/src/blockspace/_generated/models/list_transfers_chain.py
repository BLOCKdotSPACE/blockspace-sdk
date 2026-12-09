from typing import Literal

ListTransfersChain = Literal["btc"]

LIST_TRANSFERS_CHAIN_VALUES: set[ListTransfersChain] = {
    "btc",
}


def check_list_transfers_chain(value: str) -> ListTransfersChain:
    if value in LIST_TRANSFERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TRANSFERS_CHAIN_VALUES!r}"
    )
