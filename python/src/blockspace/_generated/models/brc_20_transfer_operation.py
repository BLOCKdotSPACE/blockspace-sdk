from typing import Literal

Brc20TransferOperation = Literal["deploy", "mint", "transfer"]

BRC_20_TRANSFER_OPERATION_VALUES: set[Brc20TransferOperation] = {
    "deploy",
    "mint",
    "transfer",
}


def check_brc_20_transfer_operation(value: str) -> Brc20TransferOperation:
    if value in BRC_20_TRANSFER_OPERATION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BRC_20_TRANSFER_OPERATION_VALUES!r}"
    )
