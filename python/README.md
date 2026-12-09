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

Source, the TypeScript SDK and the full guide:
https://github.com/BLOCKdotSPACE/blockspace-sdk
