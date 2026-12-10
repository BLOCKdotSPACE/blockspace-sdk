from typing import Literal

ListCollectionsChain = Literal["btc"]

LIST_COLLECTIONS_CHAIN_VALUES: set[ListCollectionsChain] = {
    "btc",
}


def check_list_collections_chain(value: str) -> ListCollectionsChain:
    if value in LIST_COLLECTIONS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_COLLECTIONS_CHAIN_VALUES!r}"
    )
