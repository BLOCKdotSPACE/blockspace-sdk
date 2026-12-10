from typing import Literal

CreateWalletChallengeChain = Literal["btc"]

CREATE_WALLET_CHALLENGE_CHAIN_VALUES: set[CreateWalletChallengeChain] = {
    "btc",
}


def check_create_wallet_challenge_chain(value: str) -> CreateWalletChallengeChain:
    if value in CREATE_WALLET_CHALLENGE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_WALLET_CHALLENGE_CHAIN_VALUES!r}"
    )
