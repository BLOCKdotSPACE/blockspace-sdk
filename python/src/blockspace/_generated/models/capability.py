from typing import Literal

Capability = Literal[
    "analytics", "broadcast", "chain", "fees", "inscribe", "psbt", "wallet"
]

CAPABILITY_VALUES: set[Capability] = {
    "analytics",
    "broadcast",
    "chain",
    "fees",
    "inscribe",
    "psbt",
    "wallet",
}


def check_capability(value: str) -> Capability:
    if value in CAPABILITY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CAPABILITY_VALUES!r}"
    )
