from typing import Literal

ListCollectionsFamily = Literal["atomicals-nft", "sat", "src101_name", "xcp_asset"]

LIST_COLLECTIONS_FAMILY_VALUES: set[ListCollectionsFamily] = {
    "atomicals-nft",
    "sat",
    "src101_name",
    "xcp_asset",
}


def check_list_collections_family(value: str) -> ListCollectionsFamily:
    if value in LIST_COLLECTIONS_FAMILY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_COLLECTIONS_FAMILY_VALUES!r}"
    )
