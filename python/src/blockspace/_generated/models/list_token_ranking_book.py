from typing import Literal

ListTokenRankingBook = Literal["a", "b", "c"]

LIST_TOKEN_RANKING_BOOK_VALUES: set[ListTokenRankingBook] = {
    "a",
    "b",
    "c",
}


def check_list_token_ranking_book(value: str) -> ListTokenRankingBook:
    if value in LIST_TOKEN_RANKING_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKEN_RANKING_BOOK_VALUES!r}"
    )
