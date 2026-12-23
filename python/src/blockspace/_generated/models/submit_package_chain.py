from typing import Literal

SubmitPackageChain = Literal["btc"]

SUBMIT_PACKAGE_CHAIN_VALUES: set[SubmitPackageChain] = {
    "btc",
}


def check_submit_package_chain(value: str) -> SubmitPackageChain:
    if value in SUBMIT_PACKAGE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUBMIT_PACKAGE_CHAIN_VALUES!r}"
    )
