from typing import Literal

CensusLookupKind = Literal["block", "height", "tx"]

CENSUS_LOOKUP_KIND_VALUES: set[CensusLookupKind] = {
    "block",
    "height",
    "tx",
}


def check_census_lookup_kind(value: str) -> CensusLookupKind:
    if value in CENSUS_LOOKUP_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CENSUS_LOOKUP_KIND_VALUES!r}"
    )
