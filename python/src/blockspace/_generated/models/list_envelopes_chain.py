from typing import Literal

ListEnvelopesChain = Literal["btc"]

LIST_ENVELOPES_CHAIN_VALUES: set[ListEnvelopesChain] = {
    "btc",
}


def check_list_envelopes_chain(value: str) -> ListEnvelopesChain:
    if value in LIST_ENVELOPES_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ENVELOPES_CHAIN_VALUES!r}"
    )
