from typing import Literal

TransactionStatusReadDataStatus = Literal["confirmed", "mempool", "not_found"]

TRANSACTION_STATUS_READ_DATA_STATUS_VALUES: set[TransactionStatusReadDataStatus] = {
    "confirmed",
    "mempool",
    "not_found",
}


def check_transaction_status_read_data_status(
    value: str,
) -> TransactionStatusReadDataStatus:
    if value in TRANSACTION_STATUS_READ_DATA_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {TRANSACTION_STATUS_READ_DATA_STATUS_VALUES!r}"
    )
