from typing import Literal

CreateBrc20DeployChain = Literal["btc"]

CREATE_BRC_20_DEPLOY_CHAIN_VALUES: set[CreateBrc20DeployChain] = {
    "btc",
}


def check_create_brc_20_deploy_chain(value: str) -> CreateBrc20DeployChain:
    if value in CREATE_BRC_20_DEPLOY_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_BRC_20_DEPLOY_CHAIN_VALUES!r}"
    )
