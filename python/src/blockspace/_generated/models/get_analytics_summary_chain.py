from typing import Literal

GetAnalyticsSummaryChain = Literal["btc"]

GET_ANALYTICS_SUMMARY_CHAIN_VALUES: set[GetAnalyticsSummaryChain] = {
    "btc",
}


def check_get_analytics_summary_chain(value: str) -> GetAnalyticsSummaryChain:
    if value in GET_ANALYTICS_SUMMARY_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ANALYTICS_SUMMARY_CHAIN_VALUES!r}"
    )
