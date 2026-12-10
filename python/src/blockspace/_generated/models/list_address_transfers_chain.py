from typing import Literal

ListAddressTransfersChain = Literal["btc"]

LIST_ADDRESS_TRANSFERS_CHAIN_VALUES: set[ListAddressTransfersChain] = {
    "btc",
}


def check_list_address_transfers_chain(value: str) -> ListAddressTransfersChain:
    if value in LIST_ADDRESS_TRANSFERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_TRANSFERS_CHAIN_VALUES!r}"
    )
