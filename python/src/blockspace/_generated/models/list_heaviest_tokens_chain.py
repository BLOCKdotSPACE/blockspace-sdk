from typing import Literal

ListHeaviestTokensChain = Literal["btc"]

LIST_HEAVIEST_TOKENS_CHAIN_VALUES: set[ListHeaviestTokensChain] = {
    "btc",
}


def check_list_heaviest_tokens_chain(value: str) -> ListHeaviestTokensChain:
    if value in LIST_HEAVIEST_TOKENS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_HEAVIEST_TOKENS_CHAIN_VALUES!r}"
    )
