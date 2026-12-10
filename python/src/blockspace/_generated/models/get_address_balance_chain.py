from typing import Literal

GetAddressBalanceChain = Literal["btc"]

GET_ADDRESS_BALANCE_CHAIN_VALUES: set[GetAddressBalanceChain] = {
    "btc",
}


def check_get_address_balance_chain(value: str) -> GetAddressBalanceChain:
    if value in GET_ADDRESS_BALANCE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADDRESS_BALANCE_CHAIN_VALUES!r}"
    )
