from typing import Literal

ListAddressTransfersDirection = Literal["any", "in", "out"]

LIST_ADDRESS_TRANSFERS_DIRECTION_VALUES: set[ListAddressTransfersDirection] = {
    "any",
    "in",
    "out",
}


def check_list_address_transfers_direction(value: str) -> ListAddressTransfersDirection:
    if value in LIST_ADDRESS_TRANSFERS_DIRECTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_TRANSFERS_DIRECTION_VALUES!r}"
    )
