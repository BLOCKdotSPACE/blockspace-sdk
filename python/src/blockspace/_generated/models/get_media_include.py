from typing import Literal

GetMediaInclude = Literal["content"]

GET_MEDIA_INCLUDE_VALUES: set[GetMediaInclude] = {
    "content",
}


def check_get_media_include(value: str) -> GetMediaInclude:
    if value in GET_MEDIA_INCLUDE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_MEDIA_INCLUDE_VALUES!r}"
    )
