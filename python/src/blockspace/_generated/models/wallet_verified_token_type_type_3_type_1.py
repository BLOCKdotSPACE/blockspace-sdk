from typing import Literal

WalletVerifiedTokenTypeType3Type1 = Literal["Bearer"]

WALLET_VERIFIED_TOKEN_TYPE_TYPE_3_TYPE_1_VALUES: set[
    WalletVerifiedTokenTypeType3Type1
] = {
    "Bearer",
}


def check_wallet_verified_token_type_type_3_type_1(
    value: str,
) -> WalletVerifiedTokenTypeType3Type1:
    if value in WALLET_VERIFIED_TOKEN_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WALLET_VERIFIED_TOKEN_TYPE_TYPE_3_TYPE_1_VALUES!r}"
    )
