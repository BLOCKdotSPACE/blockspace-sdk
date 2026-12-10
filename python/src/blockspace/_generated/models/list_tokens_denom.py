from typing import Literal

ListTokensDenom = Literal["bytes", "vbytes"]

LIST_TOKENS_DENOM_VALUES: set[ListTokensDenom] = {
    "bytes",
    "vbytes",
}


def check_list_tokens_denom(value: str) -> ListTokensDenom:
    if value in LIST_TOKENS_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_TOKENS_DENOM_VALUES!r}"
    )
