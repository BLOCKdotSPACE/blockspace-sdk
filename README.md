# Blockspace SDKs

Python and TypeScript clients for the Blockspace platform API (`/v1`): indexed
Bitcoin data (`chain`, `analytics`, `wallet`, `fees`), client-signed inscribing
(`psbt`, `broadcast`) and, on test networks, inscribing with server-held keys
(`inscribe`).

Both are generated from one contract, `contract/platform.openapi.yaml`, a
pinned copy of `contracts/platform.openapi.yaml` in Scribbitt/backend-core
(`contract/SOURCE` names the commit). A thin hand-written layer in each adds:

- `X-Blockspace-Key` on every request; the optional end-user token as
  `Authorization: Bearer` only on routes that take one;
- network selection with no default: `client.btc.mainnet`, `.testnet4`, `.signet`
  (`inscribe` exists on test networks only);
- automatic retry of `202 resolving` reads after `Retry-After`, bounded by
  `max_resolve_wait` / `maxResolveWait` (60 s);
- paging: `.iter()` / `.pages()` follow `next` until it is null;
- the error envelope as `BlockspaceError` (`status`, `code`, `message`,
  request id, `details`, `retry_after`);
- a PSBT helper: the unsigned commit and reveal PSBTs, their total fee, and a
  signer hook. The SDK never holds a key; your wallet signs.

## Python (`pip install blockspace`)

```python
from blockspace import Client, BlockspaceError

client = Client("https://api.block.space", key="bs_sec_...")

page = client.btc.mainnet.chain.list_blocks(limit=10)
for transfer in client.btc.mainnet.chain.list_transfers.iter(protocol="rune"):
    print(transfer.txid)

try:
    client.btc.testnet4.wallet.get_address_balance(address="tb1p...")
except BlockspaceError as e:
    print(e.code, e.request_id)

# Client-signed inscribing (mainnet or test networks):
plan = client.btc.testnet4.psbt_plan(request)          # dict or models.PsbtInscriptionRequest
print(plan.total_fee_sats, plan.inscription_ids)
signed = plan.sign(lambda psbts, plan: my_wallet.sign_all(psbts))
plan.broadcast(signed)

# Inscribing with server-held keys (test networks), for one end user:
user = client.with_user_token(user_token)
user.btc.signet.inscribe.create_batch(body={...})
```

## TypeScript (`npm install @blockdotspace/sdk`)

```ts
import { Client, BlockspaceError } from "@blockdotspace/sdk";

const client = new Client({ baseUrl: "https://api.block.space", key: "bs_pub_..." });

const page = await client.btc.mainnet.chain.listBlocks({ limit: 10 });
for await (const t of client.btc.mainnet.chain.listTransfers.iter({ protocol: "rune" })) console.log(t.txid);

const plan = await client.btc.testnet4.psbtPlan(request);
console.log(plan.totalFeeSats);
const signed = await plan.sign((psbts) => wallet.signPsbts(psbts)); // e.g. a browser wallet
await plan.broadcast(signed);
```

Every argument (path parameters other than chain and network, query
parameters, and `body`) goes in one object; types come from the contract.
Publishable keys (`bs_pub_`) are read-only and may ship in a browser; secret
keys (`bs_sec_`) never should.

## Development

```sh
nix develop
just tools          # pinned generators and the Prism mock
just generate       # regenerate both SDKs from contract/
just check-drift    # what CI runs: contract checksum + generated code up to date
just test           # pytest + mypy --strict, node:test + tsc --strict, against the mock
just mock           # the contract on http://127.0.0.1:4010
just update-contract <backend-core ref>
```

Generated code (`python/src/blockspace/_generated/`, `*/operations.*`,
`typescript/src/schema.ts`) is never edited by hand. Releasing: `docs/RELEASING.md`.
