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

Keys are `bs_pub_` / `bs_sec_` (legacy `bs_pk_` / `bs_sk_` keys still work).
Every call takes a last argument `{ signal, onResponse }`: `signal` cancels the
call, including `202` retries and paging; `onResponse` gets
`{ status, headers, requestId }` of each successful answer. `OPERATIONS`
(method, path, `testOnly`, `keyed` per operation) is exported. For your own
resolving UI, pass `maxResolveWait: 0`, catch `ResolvingTimeout` and use its
`retryAfter` and `requestId`.

## Install

Each `ts-vX.Y.Z` tag is a GitHub Release with the `npm pack` tarball and a
`SHA256SUMS` (public npm comes later). Install only a download that matches it
(`sha256sum` is GNU coreutils; on macOS use `shasum -a 256 -c`):

```sh
V=X.Y.Z
base=https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/ts-v$V
curl -fsSLO "$base/blockdotspace-sdk-$V.tgz" -fsSLO "$base/SHA256SUMS"
sha256sum -c --ignore-missing SHA256SUMS &&
  npm install "./blockdotspace-sdk-$V.tgz"
```

Installing straight from the Release URL works too, but trusts the first
download (npm's lockfile integrity, sha512, only pins it for later installs):
`npm install https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/download/ts-vX.Y.Z/blockdotspace-sdk-X.Y.Z.tgz`.

Source, the Python SDK and the full guide:
https://github.com/BLOCKdotSPACE/blockspace-sdk
