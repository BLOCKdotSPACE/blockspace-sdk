from typing import Literal

GetMediaChain = Literal["btc"]

GET_MEDIA_CHAIN_VALUES: set[GetMediaChain] = {
    "btc",
}


def check_get_media_chain(value: str) -> GetMediaChain:
    if value in GET_MEDIA_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MEDIA_CHAIN_VALUES!r}"
    )
