from typing import Literal

ListTokensChain = Literal["btc"]

LIST_TOKENS_CHAIN_VALUES: set[ListTokensChain] = {
    "btc",
}


def check_list_tokens_chain(value: str) -> ListTokensChain:
    if value in LIST_TOKENS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKENS_CHAIN_VALUES!r}"
    )
