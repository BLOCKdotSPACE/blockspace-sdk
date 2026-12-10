from typing import Literal

ListSatRankingBook = Literal["a", "b", "c"]

LIST_SAT_RANKING_BOOK_VALUES: set[ListSatRankingBook] = {
    "a",
    "b",
    "c",
}


def check_list_sat_ranking_book(value: str) -> ListSatRankingBook:
    if value in LIST_SAT_RANKING_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_SAT_RANKING_BOOK_VALUES!r}"
    )
