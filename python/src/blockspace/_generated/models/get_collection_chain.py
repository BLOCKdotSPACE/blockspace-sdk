from typing import Literal

GetCollectionChain = Literal["btc"]

GET_COLLECTION_CHAIN_VALUES: set[GetCollectionChain] = {
    "btc",
}


def check_get_collection_chain(value: str) -> GetCollectionChain:
    if value in GET_COLLECTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_COLLECTION_CHAIN_VALUES!r}"
    )
