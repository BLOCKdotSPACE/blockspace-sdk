from typing import Literal

ListSatRankingSub = Literal["bitmap", "brc20-carrier", "cat21", "inscriptions", "sns"]

LIST_SAT_RANKING_SUB_VALUES: set[ListSatRankingSub] = {
    "bitmap",
    "brc20-carrier",
    "cat21",
    "inscriptions",
    "sns",
}


def check_list_sat_ranking_sub(value: str) -> ListSatRankingSub:
    if value in LIST_SAT_RANKING_SUB_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_SAT_RANKING_SUB_VALUES!r}"
    )
