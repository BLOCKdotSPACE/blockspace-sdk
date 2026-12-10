from typing import Literal

ResolvingStatus = Literal["resolving"]

RESOLVING_STATUS_VALUES: set[ResolvingStatus] = {
    "resolving",
}


def check_resolving_status(value: str) -> ResolvingStatus:
    if value in RESOLVING_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RESOLVING_STATUS_VALUES!r}"
    )
