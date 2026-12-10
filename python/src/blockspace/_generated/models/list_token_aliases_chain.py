from typing import Literal

ListTokenAliasesChain = Literal["btc"]

LIST_TOKEN_ALIASES_CHAIN_VALUES: set[ListTokenAliasesChain] = {
    "btc",
}


def check_list_token_aliases_chain(value: str) -> ListTokenAliasesChain:
    if value in LIST_TOKEN_ALIASES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKEN_ALIASES_CHAIN_VALUES!r}"
    )
