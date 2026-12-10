from typing import Literal

GetBatchStatsChain = Literal["btc"]

GET_BATCH_STATS_CHAIN_VALUES: set[GetBatchStatsChain] = {
    "btc",
}


def check_get_batch_stats_chain(value: str) -> GetBatchStatsChain:
    if value in GET_BATCH_STATS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_BATCH_STATS_CHAIN_VALUES!r}"
    )
