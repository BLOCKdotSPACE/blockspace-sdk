from typing import Literal

ListAddressRankingDenom = Literal["bytes", "vbytes"]

LIST_ADDRESS_RANKING_DENOM_VALUES: set[ListAddressRankingDenom] = {
    "bytes",
    "vbytes",
}


def check_list_address_ranking_denom(value: str) -> ListAddressRankingDenom:
    if value in LIST_ADDRESS_RANKING_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_RANKING_DENOM_VALUES!r}"
    )
