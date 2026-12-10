from typing import Literal

ListTokensBook = Literal["a", "b", "c"]

LIST_TOKENS_BOOK_VALUES: set[ListTokensBook] = {
    "a",
    "b",
    "c",
}


def check_list_tokens_book(value: str) -> ListTokensBook:
    if value in LIST_TOKENS_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKENS_BOOK_VALUES!r}"
    )
