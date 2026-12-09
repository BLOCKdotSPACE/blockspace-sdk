from typing import Literal

ListAddressRankingCoverageBook = Literal["a", "b", "c"]

LIST_ADDRESS_RANKING_COVERAGE_BOOK_VALUES: set[ListAddressRankingCoverageBook] = {
    "a",
    "b",
    "c",
}


def check_list_address_ranking_coverage_book(
    value: str,
) -> ListAddressRankingCoverageBook:
    if value in LIST_ADDRESS_RANKING_COVERAGE_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_RANKING_COVERAGE_BOOK_VALUES!r}"
    )
