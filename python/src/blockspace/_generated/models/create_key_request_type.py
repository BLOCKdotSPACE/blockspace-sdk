from typing import Literal

CreateKeyRequestType = Literal["publishable", "secret"]

CREATE_KEY_REQUEST_TYPE_VALUES: set[CreateKeyRequestType] = {
    "publishable",
    "secret",
}


def check_create_key_request_type(value: str) -> CreateKeyRequestType:
    if value in CREATE_KEY_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_KEY_REQUEST_TYPE_VALUES!r}"
    )
