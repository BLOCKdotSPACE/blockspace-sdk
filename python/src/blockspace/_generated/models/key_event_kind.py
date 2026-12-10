from typing import Literal

KeyEventKind = Literal["expired", "minted", "revoked", "usage"]

KEY_EVENT_KIND_VALUES: set[KeyEventKind] = {
    "expired",
    "minted",
    "revoked",
    "usage",
}


def check_key_event_kind(value: str) -> KeyEventKind:
    if value in KEY_EVENT_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {KEY_EVENT_KIND_VALUES!r}"
    )
