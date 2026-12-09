from typing import Literal

ListBrc20DeploysChain = Literal["btc"]

LIST_BRC_20_DEPLOYS_CHAIN_VALUES: set[ListBrc20DeploysChain] = {
    "btc",
}


def check_list_brc_20_deploys_chain(value: str) -> ListBrc20DeploysChain:
    if value in LIST_BRC_20_DEPLOYS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BRC_20_DEPLOYS_CHAIN_VALUES!r}"
    )
