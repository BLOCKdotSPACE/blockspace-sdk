from typing import Literal

ListAddressRankingBook = Literal["a", "b", "c"]

LIST_ADDRESS_RANKING_BOOK_VALUES: set[ListAddressRankingBook] = {
    "a",
    "b",
    "c",
}


def check_list_address_ranking_book(value: str) -> ListAddressRankingBook:
    if value in LIST_ADDRESS_RANKING_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_RANKING_BOOK_VALUES!r}"
    )
