from typing import Literal

GetTransactionStatusChain = Literal["btc"]

GET_TRANSACTION_STATUS_CHAIN_VALUES: set[GetTransactionStatusChain] = {
    "btc",
}


def check_get_transaction_status_chain(value: str) -> GetTransactionStatusChain:
    if value in GET_TRANSACTION_STATUS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_TRANSACTION_STATUS_CHAIN_VALUES!r}"
    )
