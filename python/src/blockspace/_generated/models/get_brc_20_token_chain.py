from typing import Literal

GetBrc20TokenChain = Literal["btc"]

GET_BRC_20_TOKEN_CHAIN_VALUES: set[GetBrc20TokenChain] = {
    "btc",
}


def check_get_brc_20_token_chain(value: str) -> GetBrc20TokenChain:
    if value in GET_BRC_20_TOKEN_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BRC_20_TOKEN_CHAIN_VALUES!r}"
    )
