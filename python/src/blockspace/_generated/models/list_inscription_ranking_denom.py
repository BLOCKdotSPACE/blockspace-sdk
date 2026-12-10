from typing import Literal

ListInscriptionRankingDenom = Literal["bytes", "vbytes"]

LIST_INSCRIPTION_RANKING_DENOM_VALUES: set[ListInscriptionRankingDenom] = {
    "bytes",
    "vbytes",
}


def check_list_inscription_ranking_denom(value: str) -> ListInscriptionRankingDenom:
    if value in LIST_INSCRIPTION_RANKING_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INSCRIPTION_RANKING_DENOM_VALUES!r}"
    )
