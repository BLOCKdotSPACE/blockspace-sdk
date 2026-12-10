from typing import Literal

RemoveMediaCollectionItemChain = Literal["btc"]

REMOVE_MEDIA_COLLECTION_ITEM_CHAIN_VALUES: set[RemoveMediaCollectionItemChain] = {
    "btc",
}


def check_remove_media_collection_item_chain(
    value: str,
) -> RemoveMediaCollectionItemChain:
    if value in REMOVE_MEDIA_COLLECTION_ITEM_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REMOVE_MEDIA_COLLECTION_ITEM_CHAIN_VALUES!r}"
    )
