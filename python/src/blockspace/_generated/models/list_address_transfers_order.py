from typing import Literal

ListAddressTransfersOrder = Literal["asc", "desc"]

LIST_ADDRESS_TRANSFERS_ORDER_VALUES: set[ListAddressTransfersOrder] = {
    "asc",
    "desc",
}


def check_list_address_transfers_order(value: str) -> ListAddressTransfersOrder:
    if value in LIST_ADDRESS_TRANSFERS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_TRANSFERS_ORDER_VALUES!r}"
    )
