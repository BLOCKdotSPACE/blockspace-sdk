from typing import Literal

BroadcastTransactionsChain = Literal["btc"]

BROADCAST_TRANSACTIONS_CHAIN_VALUES: set[BroadcastTransactionsChain] = {
    "btc",
}


def check_broadcast_transactions_chain(value: str) -> BroadcastTransactionsChain:
    if value in BROADCAST_TRANSACTIONS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BROADCAST_TRANSACTIONS_CHAIN_VALUES!r}"
    )
