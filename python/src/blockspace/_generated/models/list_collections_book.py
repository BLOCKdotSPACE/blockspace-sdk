from typing import Literal

ListCollectionsBook = Literal["a", "b", "c"]

LIST_COLLECTIONS_BOOK_VALUES: set[ListCollectionsBook] = {
    "a",
    "b",
    "c",
}


def check_list_collections_book(value: str) -> ListCollectionsBook:
    if value in LIST_COLLECTIONS_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_COLLECTIONS_BOOK_VALUES!r}"
    )
