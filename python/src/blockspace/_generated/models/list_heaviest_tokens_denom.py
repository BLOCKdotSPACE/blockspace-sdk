from typing import Literal

ListHeaviestTokensDenom = Literal["bytes", "vbytes"]

LIST_HEAVIEST_TOKENS_DENOM_VALUES: set[ListHeaviestTokensDenom] = {
    "bytes",
    "vbytes",
}


def check_list_heaviest_tokens_denom(value: str) -> ListHeaviestTokensDenom:
    if value in LIST_HEAVIEST_TOKENS_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_HEAVIEST_TOKENS_DENOM_VALUES!r}"
    )
