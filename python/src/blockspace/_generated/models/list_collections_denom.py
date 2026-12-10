from typing import Literal

ListCollectionsDenom = Literal["bytes", "vbytes"]

LIST_COLLECTIONS_DENOM_VALUES: set[ListCollectionsDenom] = {
    "bytes",
    "vbytes",
}


def check_list_collections_denom(value: str) -> ListCollectionsDenom:
    if value in LIST_COLLECTIONS_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_COLLECTIONS_DENOM_VALUES!r}"
    )
