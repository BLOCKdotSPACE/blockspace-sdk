from typing import Literal

ListProtocolsChain = Literal["btc"]

LIST_PROTOCOLS_CHAIN_VALUES: set[ListProtocolsChain] = {
    "btc",
}


def check_list_protocols_chain(value: str) -> ListProtocolsChain:
    if value in LIST_PROTOCOLS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PROTOCOLS_CHAIN_VALUES!r}"
    )
