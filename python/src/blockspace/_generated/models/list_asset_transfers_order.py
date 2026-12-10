from typing import Literal

ListAssetTransfersOrder = Literal["asc", "desc"]

LIST_ASSET_TRANSFERS_ORDER_VALUES: set[ListAssetTransfersOrder] = {
    "asc",
    "desc",
}


def check_list_asset_transfers_order(value: str) -> ListAssetTransfersOrder:
    if value in LIST_ASSET_TRANSFERS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ASSET_TRANSFERS_ORDER_VALUES!r}"
    )
