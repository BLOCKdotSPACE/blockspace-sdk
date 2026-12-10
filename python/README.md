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
`SHA256SUMS` (public PyPI comes later). Install only a download that matches it
(`sha256sum` is GNU coreutils; on macOS use `shasum -a 256 -c`):

```sh
V=X.Y.Z
base=https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/py-v$V
curl -fsSLO "$base/blockspace-$V-py3-none-any.whl" -fsSLO "$base/SHA256SUMS"
sha256sum -c --ignore-missing SHA256SUMS &&
  pip install "./blockspace-$V-py3-none-any.whl"
```

Installing straight from the Release URL works too, but checks nothing:
`pip install https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/py-vX.Y.Z/blockspace-X.Y.Z-py3-none-any.whl`.

Source, the TypeScript SDK and the full guide:
https://github.com/BLOCKdotSPACE/blockspace-sdk
