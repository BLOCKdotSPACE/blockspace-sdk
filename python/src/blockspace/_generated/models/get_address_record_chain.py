from typing import Literal

GetAddressRecordChain = Literal["btc"]

GET_ADDRESS_RECORD_CHAIN_VALUES: set[GetAddressRecordChain] = {
    "btc",
}


def check_get_address_record_chain(value: str) -> GetAddressRecordChain:
    if value in GET_ADDRESS_RECORD_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADDRESS_RECORD_CHAIN_VALUES!r}"
    )
