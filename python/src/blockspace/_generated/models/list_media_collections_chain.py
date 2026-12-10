from typing import Literal

ListMediaCollectionsChain = Literal["btc"]

LIST_MEDIA_COLLECTIONS_CHAIN_VALUES: set[ListMediaCollectionsChain] = {
    "btc",
}


def check_list_media_collections_chain(value: str) -> ListMediaCollectionsChain:
    if value in LIST_MEDIA_COLLECTIONS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_MEDIA_COLLECTIONS_CHAIN_VALUES!r}"
    )
