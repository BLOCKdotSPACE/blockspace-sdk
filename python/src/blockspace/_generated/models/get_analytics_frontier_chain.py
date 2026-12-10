from typing import Literal

GetAnalyticsFrontierChain = Literal["btc"]

GET_ANALYTICS_FRONTIER_CHAIN_VALUES: set[GetAnalyticsFrontierChain] = {
    "btc",
}


def check_get_analytics_frontier_chain(value: str) -> GetAnalyticsFrontierChain:
    if value in GET_ANALYTICS_FRONTIER_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ANALYTICS_FRONTIER_CHAIN_VALUES!r}"
    )
