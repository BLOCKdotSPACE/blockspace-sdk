from typing import Literal

SubmitPackageResultResultsItemStatus = Literal["accepted", "rejected"]

SUBMIT_PACKAGE_RESULT_RESULTS_ITEM_STATUS_VALUES: set[
    SubmitPackageResultResultsItemStatus
] = {
    "accepted",
    "rejected",
}


def check_submit_package_result_results_item_status(
    value: str,
) -> SubmitPackageResultResultsItemStatus:
    if value in SUBMIT_PACKAGE_RESULT_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUBMIT_PACKAGE_RESULT_RESULTS_ITEM_STATUS_VALUES!r}"
    )
