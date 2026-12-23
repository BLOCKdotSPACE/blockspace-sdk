from typing import Literal

TestTransactionsChain = Literal["btc"]

TEST_TRANSACTIONS_CHAIN_VALUES: set[TestTransactionsChain] = {
    "btc",
}


def check_test_transactions_chain(value: str) -> TestTransactionsChain:
    if value in TEST_TRANSACTIONS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {TEST_TRANSACTIONS_CHAIN_VALUES!r}"
    )
