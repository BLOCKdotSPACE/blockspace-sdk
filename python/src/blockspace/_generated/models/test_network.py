from typing import Literal

TestNetwork = Literal["signet", "testnet4"]

TEST_NETWORK_VALUES: set[TestNetwork] = {
    "signet",
    "testnet4",
}


def check_test_network(value: str) -> TestNetwork:
    if value in TEST_NETWORK_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {TEST_NETWORK_VALUES!r}"
    )
