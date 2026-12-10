from typing import Literal

AddMediaCollectionItemsChain = Literal["btc"]

ADD_MEDIA_COLLECTION_ITEMS_CHAIN_VALUES: set[AddMediaCollectionItemsChain] = {
    "btc",
}


def check_add_media_collection_items_chain(value: str) -> AddMediaCollectionItemsChain:
    if value in ADD_MEDIA_COLLECTION_ITEMS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_MEDIA_COLLECTION_ITEMS_CHAIN_VALUES!r}"
    )
