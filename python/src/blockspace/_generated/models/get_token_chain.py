from typing import Literal

GetTokenChain = Literal["btc"]

GET_TOKEN_CHAIN_VALUES: set[GetTokenChain] = {
    "btc",
}


def check_get_token_chain(value: str) -> GetTokenChain:
    if value in GET_TOKEN_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TOKEN_CHAIN_VALUES!r}"
    )
