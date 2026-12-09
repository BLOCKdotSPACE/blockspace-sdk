from typing import Literal

ListTokenRankingChain = Literal["btc"]

LIST_TOKEN_RANKING_CHAIN_VALUES: set[ListTokenRankingChain] = {
    "btc",
}


def check_list_token_ranking_chain(value: str) -> ListTokenRankingChain:
    if value in LIST_TOKEN_RANKING_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKEN_RANKING_CHAIN_VALUES!r}"
    )
