from typing import Literal

ListAddressRankingCoverageChain = Literal["btc"]

LIST_ADDRESS_RANKING_COVERAGE_CHAIN_VALUES: set[ListAddressRankingCoverageChain] = {
    "btc",
}


def check_list_address_ranking_coverage_chain(
    value: str,
) -> ListAddressRankingCoverageChain:
    if value in LIST_ADDRESS_RANKING_COVERAGE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_RANKING_COVERAGE_CHAIN_VALUES!r}"
    )
