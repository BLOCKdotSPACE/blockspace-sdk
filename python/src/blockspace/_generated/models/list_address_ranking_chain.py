from typing import Literal

ListAddressRankingChain = Literal["btc"]

LIST_ADDRESS_RANKING_CHAIN_VALUES: set[ListAddressRankingChain] = {
    "btc",
}


def check_list_address_ranking_chain(value: str) -> ListAddressRankingChain:
    if value in LIST_ADDRESS_RANKING_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_RANKING_CHAIN_VALUES!r}"
    )
