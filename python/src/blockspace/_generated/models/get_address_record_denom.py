from typing import Literal

GetAddressRecordDenom = Literal["bytes", "vbytes"]

GET_ADDRESS_RECORD_DENOM_VALUES: set[GetAddressRecordDenom] = {
    "bytes",
    "vbytes",
}


def check_get_address_record_denom(value: str) -> GetAddressRecordDenom:
    if value in GET_ADDRESS_RECORD_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADDRESS_RECORD_DENOM_VALUES!r}"
    )
