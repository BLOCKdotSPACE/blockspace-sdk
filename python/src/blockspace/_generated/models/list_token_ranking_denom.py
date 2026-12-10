from typing import Literal

ListTokenRankingDenom = Literal["bytes", "vbytes"]

LIST_TOKEN_RANKING_DENOM_VALUES: set[ListTokenRankingDenom] = {
    "bytes",
    "vbytes",
}


def check_list_token_ranking_denom(value: str) -> ListTokenRankingDenom:
    if value in LIST_TOKEN_RANKING_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKEN_RANKING_DENOM_VALUES!r}"
    )
