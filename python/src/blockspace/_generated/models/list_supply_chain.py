from typing import Literal

ListSupplyChain = Literal["btc"]

LIST_SUPPLY_CHAIN_VALUES: set[ListSupplyChain] = {
    "btc",
}


def check_list_supply_chain(value: str) -> ListSupplyChain:
    if value in LIST_SUPPLY_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_SUPPLY_CHAIN_VALUES!r}"
    )
