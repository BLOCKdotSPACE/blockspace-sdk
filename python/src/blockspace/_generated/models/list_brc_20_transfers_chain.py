from typing import Literal

ListBrc20TransfersChain = Literal["btc"]

LIST_BRC_20_TRANSFERS_CHAIN_VALUES: set[ListBrc20TransfersChain] = {
    "btc",
}


def check_list_brc_20_transfers_chain(value: str) -> ListBrc20TransfersChain:
    if value in LIST_BRC_20_TRANSFERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BRC_20_TRANSFERS_CHAIN_VALUES!r}"
    )
