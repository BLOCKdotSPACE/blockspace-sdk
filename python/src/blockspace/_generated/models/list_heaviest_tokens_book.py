from typing import Literal

ListHeaviestTokensBook = Literal["a", "b", "c"]

LIST_HEAVIEST_TOKENS_BOOK_VALUES: set[ListHeaviestTokensBook] = {
    "a",
    "b",
    "c",
}


def check_list_heaviest_tokens_book(value: str) -> ListHeaviestTokensBook:
    if value in LIST_HEAVIEST_TOKENS_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_HEAVIEST_TOKENS_BOOK_VALUES!r}"
    )
