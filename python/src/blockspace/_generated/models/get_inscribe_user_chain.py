from typing import Literal

GetInscribeUserChain = Literal["btc"]

GET_INSCRIBE_USER_CHAIN_VALUES: set[GetInscribeUserChain] = {
    "btc",
}


def check_get_inscribe_user_chain(value: str) -> GetInscribeUserChain:
    if value in GET_INSCRIBE_USER_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_INSCRIBE_USER_CHAIN_VALUES!r}"
    )
