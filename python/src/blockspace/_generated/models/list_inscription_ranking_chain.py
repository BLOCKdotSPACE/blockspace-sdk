from typing import Literal

ListInscriptionRankingChain = Literal["btc"]

LIST_INSCRIPTION_RANKING_CHAIN_VALUES: set[ListInscriptionRankingChain] = {
    "btc",
}


def check_list_inscription_ranking_chain(value: str) -> ListInscriptionRankingChain:
    if value in LIST_INSCRIPTION_RANKING_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INSCRIPTION_RANKING_CHAIN_VALUES!r}"
    )
