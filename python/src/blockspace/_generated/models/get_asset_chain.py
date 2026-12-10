from typing import Literal

GetAssetChain = Literal["btc"]

GET_ASSET_CHAIN_VALUES: set[GetAssetChain] = {
    "btc",
}


def check_get_asset_chain(value: str) -> GetAssetChain:
    if value in GET_ASSET_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ASSET_CHAIN_VALUES!r}"
    )
