from typing import Literal

ListTokensSort = Literal[
    "attributed", "content", "created", "fees", "name", "ops", "supply"
]

LIST_TOKENS_SORT_VALUES: set[ListTokensSort] = {
    "attributed",
    "content",
    "created",
    "fees",
    "name",
    "ops",
    "supply",
}


def check_list_tokens_sort(value: str) -> ListTokensSort:
    if value in LIST_TOKENS_SORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKENS_SORT_VALUES!r}"
    )
