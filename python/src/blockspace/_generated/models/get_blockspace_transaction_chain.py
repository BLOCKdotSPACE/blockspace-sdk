from typing import Literal

GetBlockspaceTransactionChain = Literal["btc"]

GET_BLOCKSPACE_TRANSACTION_CHAIN_VALUES: set[GetBlockspaceTransactionChain] = {
    "btc",
}


def check_get_blockspace_transaction_chain(value: str) -> GetBlockspaceTransactionChain:
    if value in GET_BLOCKSPACE_TRANSACTION_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BLOCKSPACE_TRANSACTION_CHAIN_VALUES!r}"
    )
