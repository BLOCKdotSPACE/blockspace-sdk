from typing import Literal

ListAssetHoldersChain = Literal["btc"]

LIST_ASSET_HOLDERS_CHAIN_VALUES: set[ListAssetHoldersChain] = {
    "btc",
}


def check_list_asset_holders_chain(value: str) -> ListAssetHoldersChain:
    if value in LIST_ASSET_HOLDERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ASSET_HOLDERS_CHAIN_VALUES!r}"
    )
