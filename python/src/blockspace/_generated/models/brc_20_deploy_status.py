from typing import Literal

Brc20DeployStatus = Literal["confirmed", "failed", "pending", "submitted"]

BRC_20_DEPLOY_STATUS_VALUES: set[Brc20DeployStatus] = {
    "confirmed",
    "failed",
    "pending",
    "submitted",
}


def check_brc_20_deploy_status(value: str) -> Brc20DeployStatus:
    if value in BRC_20_DEPLOY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BRC_20_DEPLOY_STATUS_VALUES!r}"
    )
