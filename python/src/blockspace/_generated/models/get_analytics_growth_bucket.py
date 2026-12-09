from typing import Literal

GetAnalyticsGrowthBucket = Literal[500, 1000, 2000, 5000]

GET_ANALYTICS_GROWTH_BUCKET_VALUES: set[GetAnalyticsGrowthBucket] = {
    500,
    1000,
    2000,
    5000,
}


def check_get_analytics_growth_bucket(value: int) -> GetAnalyticsGrowthBucket:
    if value in GET_ANALYTICS_GROWTH_BUCKET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ANALYTICS_GROWTH_BUCKET_VALUES!r}"
    )
