from typing import Literal

GetRawTransactionChain = Literal["btc"]

GET_RAW_TRANSACTION_CHAIN_VALUES: set[GetRawTransactionChain] = {
    "btc",
}


def check_get_raw_transaction_chain(value: str) -> GetRawTransactionChain:
    if value in GET_RAW_TRANSACTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_RAW_TRANSACTION_CHAIN_VALUES!r}"
    )
