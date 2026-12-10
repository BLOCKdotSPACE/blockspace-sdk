from typing import Literal

PsbtEstimateRequestChangeAddressType = Literal["p2tr", "p2wpkh"]

PSBT_ESTIMATE_REQUEST_CHANGE_ADDRESS_TYPE_VALUES: set[
    PsbtEstimateRequestChangeAddressType
] = {
    "p2tr",
    "p2wpkh",
}


def check_psbt_estimate_request_change_address_type(
    value: str,
) -> PsbtEstimateRequestChangeAddressType:
    if value in PSBT_ESTIMATE_REQUEST_CHANGE_ADDRESS_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PSBT_ESTIMATE_REQUEST_CHANGE_ADDRESS_TYPE_VALUES!r}"
    )
