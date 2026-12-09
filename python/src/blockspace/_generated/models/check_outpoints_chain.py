from typing import Literal

CheckOutpointsChain = Literal["btc"]

CHECK_OUTPOINTS_CHAIN_VALUES: set[CheckOutpointsChain] = {
    "btc",
}


def check_check_outpoints_chain(value: str) -> CheckOutpointsChain:
    if value in CHECK_OUTPOINTS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CHECK_OUTPOINTS_CHAIN_VALUES!r}"
    )
