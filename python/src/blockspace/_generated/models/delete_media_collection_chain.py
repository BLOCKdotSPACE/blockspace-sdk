from typing import Literal

DeleteMediaCollectionChain = Literal["btc"]

DELETE_MEDIA_COLLECTION_CHAIN_VALUES: set[DeleteMediaCollectionChain] = {
    "btc",
}


def check_delete_media_collection_chain(value: str) -> DeleteMediaCollectionChain:
    if value in DELETE_MEDIA_COLLECTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_MEDIA_COLLECTION_CHAIN_VALUES!r}"
    )
