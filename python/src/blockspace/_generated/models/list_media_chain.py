from typing import Literal

ListMediaChain = Literal["btc"]

LIST_MEDIA_CHAIN_VALUES: set[ListMediaChain] = {
    "btc",
}


def check_list_media_chain(value: str) -> ListMediaChain:
    if value in LIST_MEDIA_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_MEDIA_CHAIN_VALUES!r}"
    )
