from typing import Literal

CapabilityStatusStatus = Literal["degraded", "down", "ok", "unavailable"]

CAPABILITY_STATUS_STATUS_VALUES: set[CapabilityStatusStatus] = {
    "degraded",
    "down",
    "ok",
    "unavailable",
}


def check_capability_status_status(value: str) -> CapabilityStatusStatus:
    if value in CAPABILITY_STATUS_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CAPABILITY_STATUS_STATUS_VALUES!r}"
    )
