from typing import Literal

ListInscriptionRankingBook = Literal["a", "b", "c"]

LIST_INSCRIPTION_RANKING_BOOK_VALUES: set[ListInscriptionRankingBook] = {
    "a",
    "b",
    "c",
}


def check_list_inscription_ranking_book(value: str) -> ListInscriptionRankingBook:
    if value in LIST_INSCRIPTION_RANKING_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INSCRIPTION_RANKING_BOOK_VALUES!r}"
    )
