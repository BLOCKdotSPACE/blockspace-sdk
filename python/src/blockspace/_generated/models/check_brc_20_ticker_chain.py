from typing import Literal

CheckBrc20TickerChain = Literal["btc"]

CHECK_BRC_20_TICKER_CHAIN_VALUES: set[CheckBrc20TickerChain] = {
    "btc",
}


def check_check_brc_20_ticker_chain(value: str) -> CheckBrc20TickerChain:
    if value in CHECK_BRC_20_TICKER_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CHECK_BRC_20_TICKER_CHAIN_VALUES!r}"
    )
