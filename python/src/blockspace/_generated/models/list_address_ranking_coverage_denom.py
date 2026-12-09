from typing import Literal

ListAddressRankingCoverageDenom = Literal["bytes", "vbytes"]

LIST_ADDRESS_RANKING_COVERAGE_DENOM_VALUES: set[ListAddressRankingCoverageDenom] = {
    "bytes",
    "vbytes",
}


def check_list_address_ranking_coverage_denom(
    value: str,
) -> ListAddressRankingCoverageDenom:
    if value in LIST_ADDRESS_RANKING_COVERAGE_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_RANKING_COVERAGE_DENOM_VALUES!r}"
    )
