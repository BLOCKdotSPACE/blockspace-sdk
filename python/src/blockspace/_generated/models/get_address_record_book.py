from typing import Literal

GetAddressRecordBook = Literal["a", "b", "c"]

GET_ADDRESS_RECORD_BOOK_VALUES: set[GetAddressRecordBook] = {
    "a",
    "b",
    "c",
}


def check_get_address_record_book(value: str) -> GetAddressRecordBook:
    if value in GET_ADDRESS_RECORD_BOOK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADDRESS_RECORD_BOOK_VALUES!r}"
    )
