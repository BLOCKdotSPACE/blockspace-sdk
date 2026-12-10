from typing import Literal

ListProtocolSourcesChain = Literal["btc"]

LIST_PROTOCOL_SOURCES_CHAIN_VALUES: set[ListProtocolSourcesChain] = {
    "btc",
}


def check_list_protocol_sources_chain(value: str) -> ListProtocolSourcesChain:
    if value in LIST_PROTOCOL_SOURCES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PROTOCOL_SOURCES_CHAIN_VALUES!r}"
    )
