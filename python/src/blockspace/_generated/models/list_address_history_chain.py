from typing import Literal

ListAddressHistoryChain = Literal["btc"]

LIST_ADDRESS_HISTORY_CHAIN_VALUES: set[ListAddressHistoryChain] = {
    "btc",
}


def check_list_address_history_chain(value: str) -> ListAddressHistoryChain:
    if value in LIST_ADDRESS_HISTORY_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_HISTORY_CHAIN_VALUES!r}"
    )
