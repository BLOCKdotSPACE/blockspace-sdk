from typing import Literal

ListLandmarksChain = Literal["btc"]

LIST_LANDMARKS_CHAIN_VALUES: set[ListLandmarksChain] = {
    "btc",
}


def check_list_landmarks_chain(value: str) -> ListLandmarksChain:
    if value in LIST_LANDMARKS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_LANDMARKS_CHAIN_VALUES!r}"
    )
