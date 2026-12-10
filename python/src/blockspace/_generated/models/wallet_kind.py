from typing import Literal

WalletKind = Literal["leather", "unisat", "xverse"]

WALLET_KIND_VALUES: set[WalletKind] = {
    "leather",
    "unisat",
    "xverse",
}


def check_wallet_kind(value: str) -> WalletKind:
    if value in WALLET_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WALLET_KIND_VALUES!r}"
    )
