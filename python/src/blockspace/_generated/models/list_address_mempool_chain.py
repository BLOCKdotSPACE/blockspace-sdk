from typing import Literal

ListAddressMempoolChain = Literal["btc"]

LIST_ADDRESS_MEMPOOL_CHAIN_VALUES: set[ListAddressMempoolChain] = {
    "btc",
}


def check_list_address_mempool_chain(value: str) -> ListAddressMempoolChain:
    if value in LIST_ADDRESS_MEMPOOL_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_MEMPOOL_CHAIN_VALUES!r}"
    )
