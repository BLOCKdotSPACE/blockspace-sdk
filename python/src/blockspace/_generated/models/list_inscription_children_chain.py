from typing import Literal

ListInscriptionChildrenChain = Literal["btc"]

LIST_INSCRIPTION_CHILDREN_CHAIN_VALUES: set[ListInscriptionChildrenChain] = {
    "btc",
}


def check_list_inscription_children_chain(value: str) -> ListInscriptionChildrenChain:
    if value in LIST_INSCRIPTION_CHILDREN_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INSCRIPTION_CHILDREN_CHAIN_VALUES!r}"
    )
