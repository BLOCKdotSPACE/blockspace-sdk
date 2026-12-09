from typing import Literal

ListSatRankingChain = Literal["btc"]

LIST_SAT_RANKING_CHAIN_VALUES: set[ListSatRankingChain] = {
    "btc",
}


def check_list_sat_ranking_chain(value: str) -> ListSatRankingChain:
    if value in LIST_SAT_RANKING_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_SAT_RANKING_CHAIN_VALUES!r}"
    )
