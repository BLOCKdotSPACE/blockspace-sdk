from typing import Literal

ListInscriptionRankingBy = Literal["inscription", "sat"]

LIST_INSCRIPTION_RANKING_BY_VALUES: set[ListInscriptionRankingBy] = {
    "inscription",
    "sat",
}


def check_list_inscription_ranking_by(value: str) -> ListInscriptionRankingBy:
    if value in LIST_INSCRIPTION_RANKING_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INSCRIPTION_RANKING_BY_VALUES!r}"
    )
