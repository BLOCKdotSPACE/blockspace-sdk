from typing import Literal

UploadMediaChain = Literal["btc"]

UPLOAD_MEDIA_CHAIN_VALUES: set[UploadMediaChain] = {
    "btc",
}


def check_upload_media_chain(value: str) -> UploadMediaChain:
    if value in UPLOAD_MEDIA_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPLOAD_MEDIA_CHAIN_VALUES!r}"
    )
