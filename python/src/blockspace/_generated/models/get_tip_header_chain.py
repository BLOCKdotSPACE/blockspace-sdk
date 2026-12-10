from typing import Literal

GetTipHeaderChain = Literal["btc"]

GET_TIP_HEADER_CHAIN_VALUES: set[GetTipHeaderChain] = {
    "btc",
}


def check_get_tip_header_chain(value: str) -> GetTipHeaderChain:
    if value in GET_TIP_HEADER_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TIP_HEADER_CHAIN_VALUES!r}"
    )
