# @blockdotspace/sdk

TypeScript SDK for the Blockspace platform API (`/v1`), typed from its OpenAPI
contract, with a thin hand-written layer. ESM, Node 18+ and browsers (global
`fetch`).

```ts
import { Client } from "@blockdotspace/sdk";

const client = new Client({ baseUrl: "https://api.block.space", key: "bs_pub_..." });
const page = await client.btc.mainnet.chain.listBlocks({ limit: 10 });
for await (const block of client.btc.mainnet.chain.listBlocks.iter({ limit: 100 })) console.log(block.height);
```

## Install

Each `ts-vX.Y.Z` tag is a GitHub Release with the `npm pack` tarball and a
`SHA256SUMS` (public npm comes later). Check the download, then install it:

```sh
V=X.Y.Z
base=https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/ts-v$V
curl -fsSLO "$base/blockdotspace-sdk-$V.tgz" -fsSLO "$base/SHA256SUMS"
sha256sum -c --ignore-missing SHA256SUMS
npm install "./blockdotspace-sdk-$V.tgz"
```

Or straight from the Release:
`npm install https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/ts-vX.Y.Z/blockdotspace-sdk-X.Y.Z.tgz`.
npm then records the tarball's integrity hash in `package-lock.json` and checks
it on every later install; compare the first download with `SHA256SUMS`.

Source, the Python SDK and the full guide:
https://github.com/BLOCKdotSPACE/blockspace-sdk
