from typing import Literal

ListTokenOperationsChain = Literal["btc"]

LIST_TOKEN_OPERATIONS_CHAIN_VALUES: set[ListTokenOperationsChain] = {
    "btc",
}


def check_list_token_operations_chain(value: str) -> ListTokenOperationsChain:
    if value in LIST_TOKEN_OPERATIONS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKEN_OPERATIONS_CHAIN_VALUES!r}"
    )
