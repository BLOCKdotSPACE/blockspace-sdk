from typing import Literal

HealthNetworksItemChain = Literal["btc"]

HEALTH_NETWORKS_ITEM_CHAIN_VALUES: set[HealthNetworksItemChain] = {
    "btc",
}


def check_health_networks_item_chain(value: str) -> HealthNetworksItemChain:
    if value in HEALTH_NETWORKS_ITEM_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {HEALTH_NETWORKS_ITEM_CHAIN_VALUES!r}"
    )
