from typing import Literal

PsbtEstimateRequestFundingInputType = Literal["p2sh-p2wpkh", "p2tr", "p2wpkh"]

PSBT_ESTIMATE_REQUEST_FUNDING_INPUT_TYPE_VALUES: set[
    PsbtEstimateRequestFundingInputType
] = {
    "p2sh-p2wpkh",
    "p2tr",
    "p2wpkh",
}


def check_psbt_estimate_request_funding_input_type(
    value: str,
) -> PsbtEstimateRequestFundingInputType:
    if value in PSBT_ESTIMATE_REQUEST_FUNDING_INPUT_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PSBT_ESTIMATE_REQUEST_FUNDING_INPUT_TYPE_VALUES!r}"
    )
