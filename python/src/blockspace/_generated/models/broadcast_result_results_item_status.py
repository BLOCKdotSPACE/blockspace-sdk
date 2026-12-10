from typing import Literal

BroadcastResultResultsItemStatus = Literal["accepted", "already_known"]

BROADCAST_RESULT_RESULTS_ITEM_STATUS_VALUES: set[BroadcastResultResultsItemStatus] = {
    "accepted",
    "already_known",
}


def check_broadcast_result_results_item_status(
    value: str,
) -> BroadcastResultResultsItemStatus:
    if value in BROADCAST_RESULT_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BROADCAST_RESULT_RESULTS_ITEM_STATUS_VALUES!r}"
    )
