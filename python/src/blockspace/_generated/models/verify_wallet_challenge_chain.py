from typing import Literal

VerifyWalletChallengeChain = Literal["btc"]

VERIFY_WALLET_CHALLENGE_CHAIN_VALUES: set[VerifyWalletChallengeChain] = {
    "btc",
}


def check_verify_wallet_challenge_chain(value: str) -> VerifyWalletChallengeChain:
    if value in VERIFY_WALLET_CHALLENGE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {VERIFY_WALLET_CHALLENGE_CHAIN_VALUES!r}"
    )
