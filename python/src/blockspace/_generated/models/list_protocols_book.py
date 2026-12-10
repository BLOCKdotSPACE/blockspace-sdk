from typing import Literal

ListProtocolsBook = Literal["a", "b", "c"]

LIST_PROTOCOLS_BOOK_VALUES: set[ListProtocolsBook] = {
    "a",
    "b",
    "c",
}


def check_list_protocols_book(value: str) -> ListProtocolsBook:
    if value in LIST_PROTOCOLS_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PROTOCOLS_BOOK_VALUES!r}"
    )
