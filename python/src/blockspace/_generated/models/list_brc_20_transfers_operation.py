from typing import Literal

ListBrc20TransfersOperation = Literal[
    "burn", "deploy", "fee", "mint", "prog_deposit", "transfer", "transfer_inscribe"
]

LIST_BRC_20_TRANSFERS_OPERATION_VALUES: set[ListBrc20TransfersOperation] = {
    "burn",
    "deploy",
    "fee",
    "mint",
    "prog_deposit",
    "transfer",
    "transfer_inscribe",
}


def check_list_brc_20_transfers_operation(value: str) -> ListBrc20TransfersOperation:
    if value in LIST_BRC_20_TRANSFERS_OPERATION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_BRC_20_TRANSFERS_OPERATION_VALUES!r}"
    )
