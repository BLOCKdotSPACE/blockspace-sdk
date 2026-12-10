from typing import Literal

WalletVerifiedIdentityProvider = Literal["authentik", "wallet"]

WALLET_VERIFIED_IDENTITY_PROVIDER_VALUES: set[WalletVerifiedIdentityProvider] = {
    "authentik",
    "wallet",
}


def check_wallet_verified_identity_provider(
    value: str,
) -> WalletVerifiedIdentityProvider:
    if value in WALLET_VERIFIED_IDENTITY_PROVIDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WALLET_VERIFIED_IDENTITY_PROVIDER_VALUES!r}"
    )
