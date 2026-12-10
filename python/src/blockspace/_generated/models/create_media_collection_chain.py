from typing import Literal

CreateMediaCollectionChain = Literal["btc"]

CREATE_MEDIA_COLLECTION_CHAIN_VALUES: set[CreateMediaCollectionChain] = {
    "btc",
}


def check_create_media_collection_chain(value: str) -> CreateMediaCollectionChain:
    if value in CREATE_MEDIA_COLLECTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_MEDIA_COLLECTION_CHAIN_VALUES!r}"
    )
