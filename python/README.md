# blockspace

Python SDK for the Blockspace platform API (`/v1`), generated from its
OpenAPI contract with a thin hand-written layer.

```python
from blockspace import Client

client = Client("https://api.block.space", key="bs_sec_...")
page = client.btc.mainnet.chain.list_blocks(limit=10)
for block in client.btc.mainnet.chain.list_blocks.iter(limit=100):
    print(block.height)
```

## Install

Each `py-vX.Y.Z` tag is a GitHub Release with the wheel, the sdist and a
`SHA256SUMS` (public PyPI comes later). Check the download, then install it:

```sh
V=X.Y.Z
base=https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/py-v$V
curl -fsSLO "$base/blockspace-$V-py3-none-any.whl" -fsSLO "$base/SHA256SUMS"
sha256sum -c --ignore-missing SHA256SUMS
pip install "./blockspace-$V-py3-none-any.whl"
```

Or straight from the Release:
`pip install https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/py-vX.Y.Z/blockspace-X.Y.Z-py3-none-any.whl`.
To have pip check it on every install, pin it in `requirements.txt` with the
hash from `SHA256SUMS`:
`blockspace @ https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/py-vX.Y.Z/blockspace-X.Y.Z-py3-none-any.whl --hash=sha256:<hash>`.

Source, the TypeScript SDK and the full guide:
https://github.com/BLOCKdotSPACE/blockspace-sdk
