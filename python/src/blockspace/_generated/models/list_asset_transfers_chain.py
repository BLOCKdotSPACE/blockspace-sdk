from typing import Literal

ListAssetTransfersChain = Literal["btc"]

LIST_ASSET_TRANSFERS_CHAIN_VALUES: set[ListAssetTransfersChain] = {
    "btc",
}


def check_list_asset_transfers_chain(value: str) -> ListAssetTransfersChain:
    if value in LIST_ASSET_TRANSFERS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ASSET_TRANSFERS_CHAIN_VALUES!r}"
    )
