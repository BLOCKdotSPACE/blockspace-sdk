from typing import Literal

GetInscriptionRecordChain = Literal["btc"]

GET_INSCRIPTION_RECORD_CHAIN_VALUES: set[GetInscriptionRecordChain] = {
    "btc",
}


def check_get_inscription_record_chain(value: str) -> GetInscriptionRecordChain:
    if value in GET_INSCRIPTION_RECORD_CHAIN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_INSCRIPTION_RECORD_CHAIN_VALUES!r}"
    )
