from typing import Literal

ListAssetsChain = Literal["btc"]

LIST_ASSETS_CHAIN_VALUES: set[ListAssetsChain] = {
    "btc",
}


def check_list_assets_chain(value: str) -> ListAssetsChain:
    if value in LIST_ASSETS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ASSETS_CHAIN_VALUES!r}"
    )
