from typing import Literal

ListProtocolCoverageChain = Literal["btc"]

LIST_PROTOCOL_COVERAGE_CHAIN_VALUES: set[ListProtocolCoverageChain] = {
    "btc",
}


def check_list_protocol_coverage_chain(value: str) -> ListProtocolCoverageChain:
    if value in LIST_PROTOCOL_COVERAGE_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PROTOCOL_COVERAGE_CHAIN_VALUES!r}"
    )
