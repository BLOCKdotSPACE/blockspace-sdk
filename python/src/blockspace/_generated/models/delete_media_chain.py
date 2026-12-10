from typing import Literal

DeleteMediaChain = Literal["btc"]

DELETE_MEDIA_CHAIN_VALUES: set[DeleteMediaChain] = {
    "btc",
}


def check_delete_media_chain(value: str) -> DeleteMediaChain:
    if value in DELETE_MEDIA_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DELETE_MEDIA_CHAIN_VALUES!r}"
    )
