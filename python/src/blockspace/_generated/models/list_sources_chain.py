from typing import Literal

ListSourcesChain = Literal["btc"]

LIST_SOURCES_CHAIN_VALUES: set[ListSourcesChain] = {
    "btc",
}


def check_list_sources_chain(value: str) -> ListSourcesChain:
    if value in LIST_SOURCES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_SOURCES_CHAIN_VALUES!r}"
    )
