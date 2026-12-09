from typing import Literal

GetAssetSupplyChain = Literal["btc"]

GET_ASSET_SUPPLY_CHAIN_VALUES: set[GetAssetSupplyChain] = {
    "btc",
}


def check_get_asset_supply_chain(value: str) -> GetAssetSupplyChain:
    if value in GET_ASSET_SUPPLY_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ASSET_SUPPLY_CHAIN_VALUES!r}"
    )
