from typing import Literal

GetMediaCollectionChain = Literal["btc"]

GET_MEDIA_COLLECTION_CHAIN_VALUES: set[GetMediaCollectionChain] = {
    "btc",
}


def check_get_media_collection_chain(value: str) -> GetMediaCollectionChain:
    if value in GET_MEDIA_COLLECTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MEDIA_COLLECTION_CHAIN_VALUES!r}"
    )
