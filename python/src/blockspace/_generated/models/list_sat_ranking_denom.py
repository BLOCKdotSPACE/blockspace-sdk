from typing import Literal

ListSatRankingDenom = Literal["bytes", "vbytes"]

LIST_SAT_RANKING_DENOM_VALUES: set[ListSatRankingDenom] = {
    "bytes",
    "vbytes",
}


def check_list_sat_ranking_denom(value: str) -> ListSatRankingDenom:
    if value in LIST_SAT_RANKING_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_SAT_RANKING_DENOM_VALUES!r}"
    )
