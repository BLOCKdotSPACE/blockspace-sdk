from typing import Literal

GetAnalyticsGrowthChain = Literal["btc"]

GET_ANALYTICS_GROWTH_CHAIN_VALUES: set[GetAnalyticsGrowthChain] = {
    "btc",
}


def check_get_analytics_growth_chain(value: str) -> GetAnalyticsGrowthChain:
    if value in GET_ANALYTICS_GROWTH_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ANALYTICS_GROWTH_CHAIN_VALUES!r}"
    )
