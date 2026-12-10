from typing import Literal

ListBrc20TokensChain = Literal["btc"]

LIST_BRC_20_TOKENS_CHAIN_VALUES: set[ListBrc20TokensChain] = {
    "btc",
}


def check_list_brc_20_tokens_chain(value: str) -> ListBrc20TokensChain:
    if value in LIST_BRC_20_TOKENS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BRC_20_TOKENS_CHAIN_VALUES!r}"
    )
