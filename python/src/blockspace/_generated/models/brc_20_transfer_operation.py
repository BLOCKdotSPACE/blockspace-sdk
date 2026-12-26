from typing import Literal

Brc20TransferOperation = Literal[
    "burn", "deploy", "fee", "mint", "prog_deposit", "transfer", "transfer_inscribe"
]

BRC_20_TRANSFER_OPERATION_VALUES: set[Brc20TransferOperation] = {
    "burn",
    "deploy",
    "fee",
    "mint",
    "prog_deposit",
    "transfer",
    "transfer_inscribe",
}


def check_brc_20_transfer_operation(value: str) -> Brc20TransferOperation:
    if value in BRC_20_TRANSFER_OPERATION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BRC_20_TRANSFER_OPERATION_VALUES!r}"
    )
