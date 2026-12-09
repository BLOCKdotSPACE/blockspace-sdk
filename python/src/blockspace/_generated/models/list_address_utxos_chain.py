from typing import Literal

ListAddressUtxosChain = Literal["btc"]

LIST_ADDRESS_UTXOS_CHAIN_VALUES: set[ListAddressUtxosChain] = {
    "btc",
}


def check_list_address_utxos_chain(value: str) -> ListAddressUtxosChain:
    if value in LIST_ADDRESS_UTXOS_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADDRESS_UTXOS_CHAIN_VALUES!r}"
    )
