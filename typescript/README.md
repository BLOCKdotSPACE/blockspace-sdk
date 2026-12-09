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

Source, the Python SDK and the full guide:
https://github.com/BLOCKdotSPACE/blockspace-sdk
