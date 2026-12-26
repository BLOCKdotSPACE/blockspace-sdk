"""Type-checked by mypy --strict (pyproject [tool.mypy] files): the dynamic
surface has static types. An unused `type: ignore` is itself an error under
--strict, so each ignore below asserts that the line does not type-check."""

import pytest

from blockspace import Client, models

pytestmark = pytest.mark.unit


def usage(client: Client) -> None:
    page: models.BlockPage = client.btc.mainnet.chain.list_blocks(limit=1)
    for block in client.btc.mainnet.chain.list_blocks.iter(order="asc"):
        height: int = block.height
    client.btc.signet.inscribe.list_batches(limit=5)
    client.btc.network("testnet4").inscribe.get_inscribe_user()
    client.btc.mainnet.inscribe  # type: ignore[attr-defined]  # test networks only
    client.btc.mainnet.chain.list_blokcs()  # type: ignore[attr-defined]  # typo
    client.btc.mainnet.chain.get_block()  # type: ignore[call-arg]  # `block` is required
    client.btc.mainnet.chain.list_blocks(limit="1")  # type: ignore[arg-type]
    del page, height


def test_typing_module_imports() -> None:
    assert callable(usage)
