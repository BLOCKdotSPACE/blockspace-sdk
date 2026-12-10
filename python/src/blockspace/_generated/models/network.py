from typing import Literal

Network = Literal["mainnet", "signet", "testnet4"]

NETWORK_VALUES: set[Network] = {
    "mainnet",
    "signet",
    "testnet4",
}


def check_network(value: str) -> Network:
    if value in NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_VALUES!r}")
