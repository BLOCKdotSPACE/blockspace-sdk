from typing import Literal

InscribeUserIdentityProvider = Literal["authentik", "wallet"]

INSCRIBE_USER_IDENTITY_PROVIDER_VALUES: set[InscribeUserIdentityProvider] = {
    "authentik",
    "wallet",
}


def check_inscribe_user_identity_provider(value: str) -> InscribeUserIdentityProvider:
    if value in INSCRIBE_USER_IDENTITY_PROVIDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INSCRIBE_USER_IDENTITY_PROVIDER_VALUES!r}"
    )
