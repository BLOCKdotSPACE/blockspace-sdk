from typing import Literal

ListAddressBalancesChain = Literal["btc"]

LIST_ADDRESS_BALANCES_CHAIN_VALUES: set[ListAddressBalancesChain] = {
    "btc",
}


def check_list_address_balances_chain(value: str) -> ListAddressBalancesChain:
    if value in LIST_ADDRESS_BALANCES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_BALANCES_CHAIN_VALUES!r}"
    )
