from typing import Literal

ListProtocolsDenom = Literal["bytes", "vbytes"]

LIST_PROTOCOLS_DENOM_VALUES: set[ListProtocolsDenom] = {
    "bytes",
    "vbytes",
}


def check_list_protocols_denom(value: str) -> ListProtocolsDenom:
    if value in LIST_PROTOCOLS_DENOM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PROTOCOLS_DENOM_VALUES!r}"
    )
