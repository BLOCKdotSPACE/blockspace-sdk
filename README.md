# Blockspace SDKs

Python and TypeScript clients for the Blockspace platform API (`/v1`): indexed
Bitcoin data (`chain`, `analytics`, `wallet`, `fees`), client-signed inscribing
(`psbt`, `broadcast`) and, on test networks, inscribing with server-held keys
(`inscribe`).

Both are generated from one contract, `contract/platform.openapi.yaml`, a
pinned copy of `contracts/platform.openapi.yaml` in BLOCKdotSPACE/backend-core
(`contract/SOURCE` names the commit). A thin hand-written layer in each adds:

- each route gets only the credentials its contract names: `X-Blockspace-Key`
  on keyed routes (not on `/v1/health`, `/v1/openapi.json` or `/v1/keys`), the
  end user's token as `Authorization: Bearer` on `inscribe`, a staff
  developer's token on `/v1/keys`;
- network selection with no default: `client.btc.mainnet`, `.testnet4`, `.signet`
  (`inscribe` exists on test networks only);
- automatic retry of `202 resolving` reads after `Retry-After`, bounded by
  `max_resolve_wait` / `maxResolveWait` (60 s);
- paging: `.iter()` / `.pages()` follow `next` until it is null (only a path
  on the same API is followed, and a repeated `next` stops with an error);
- the error envelope as `BlockspaceError` (`status`, `code`, `message`,
  request id, `details`, `retry_after`);
- a PSBT helper: the unsigned commit and reveal PSBTs, their total fee, and a
  signer hook. The SDK never holds a key; your wallet signs.

## Releases

Every merge into `stable` releases: `py-vX.Y.Z` and `ts-vX.Y.Z` for each SDK
whose version is new, and `sdks-py-v…-ts-v…` with both SDKs' current files and
one `SHA256SUMS`. The newest pair is always
<https://github.com/BLOCKdotSPACE/blockspace-sdk/releases/latest>, and the git
tag `latest` points at its commit. Releases are immutable. How releasing works:
`docs/RELEASING.md`.

## Python

### Install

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

### Use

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

Answers are the generated models (`blockspace.models`); optional fields not
in an answer are `UNSET`, and the field `next` is `next_`. The client is
synchronous and typed: `client.btc.<network>.<capability>.<operation>` has
static types (mypy, IDE completion), and `inscribe` does not type-check on
`mainnet`. `staff_token=` authorises `client.platform` key management.

## TypeScript

### Install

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

### Use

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
Options: `userToken`, `staffToken`, `timeoutMs` (30 s), `maxResolveWait`
(60 s), `fetch`. Redirects are refused (they would carry the key).
Publishable keys (`bs_pub_`) are read-only and may ship in a browser; secret
keys (`bs_sec_`) never should (the client warns). Legacy `bs_pk_` / `bs_sk_`
keys still work. In a browser the platform
must expose `Retry-After` and `X-Request-Id` to CORS for the SDK to see them;
otherwise retries step by one second. `client.btc.network(name)` with a
union type is typed as the union of both shapes: narrow it first.

Every call takes a last argument `{ signal, onResponse }`: `signal` (an
`AbortSignal`) cancels the call, including `202` retries and paging;
`onResponse` gets `{ status, headers, requestId }` of each successful answer.
`OPERATIONS` (method, path, `testOnly`, `keyed` per operation) is exported.
To show your own resolving UI, set `maxResolveWait: 0`, catch
`ResolvingTimeout` and use its `retryAfter` and `requestId`. In Python,
`Client(on_response=...)` receives a `ResponseInfo(status, headers,
request_id)`, `blockspace.OPERATIONS` is the table, and `max_resolve_wait=0`
does the same; there is no per-call cancellation (the client is synchronous;
use `timeout`).

## Development

```sh
nix develop
just tools          # pinned generators and the Prism mock
just generate       # regenerate both SDKs from contract/
just check-drift    # what CI runs: contract checksum + generated code up to date
just test           # pytest (unit tier) + mypy --strict, node:test + tsc --strict, against the mock
just test-integration | just test-e2e   # against a live gateway (see Tests)
just mock           # the contract on http://127.0.0.1:4010
just update-contract <backend-core ref>
```

### Tests

Three Python tiers, chosen by pytest marker; every test carries exactly one.
Each test is one capability (`test_chain[mainnet-list_blocks]`,
`test_broadcast_is_idempotent[testnet4]`), so a JUnit report
(`--junitxml=…`, any tier) reads as a pass/fail per capability.

| Tier | Recipe | Needs | What it proves |
|---|---|---|---|
| `unit` | `just test-unit` (CI: `just test`) | nothing | the SDK layer against the Prism mock; the guards below |
| `integration` | `just test-integration` | `BLOCKSPACE_BASE_URL`, `BLOCKSPACE_API_KEY` | every `chain`, `analytics`, `wallet` and `fees` read on mainnet, testnet4 and signet, plus `platform` |
| `e2e` | `just test-e2e` | also `TREASURY_URL`, `TREASURY_TOKEN`; `BLOCKSPACE_USER_TOKEN` optional | on testnet4 and signet: a throwaway key funded by the testnet treasury, wallet reads of it, `psbt` estimate and build, local signing, `broadcast` dry run, broadcast and re-broadcast, `inscribe` sign-in (BIP-322), a batch and its payment |

Without its variables a tier skips. A read the gateway does not offer on a
network (`404 capability_unavailable`, `501 not_available`) skips with that
reason. `inscribe` signs in wallet-only unless `BLOCKSPACE_USER_TOKEN` (an end
user's token) is set, in which case the wallet is linked to that user; a
wallet-only token covers batches only. A treasury or gateway behind a private
CA needs `SSL_CERT_FILE` pointing at a bundle that holds it.

The key needs the read scopes (`chain`, `analytics`, `wallet`, `fees`) on
every network and, for e2e, `psbt`, `broadcast` and `inscribe` on testnet4
and signet only.

**Mainnet is read-only in every tier.** `python/tests/mainnet_guard.py` wraps
every httpx request of the test process: on a mainnet path only GET, HEAD and
the outpoint check pass; any other request is refused before it is sent, and
the session fails even if a test catches the refusal. The write flows are
parametrized over testnet4 and signet only, and the treasury has no mainnet.

`just test-typescript-smoke` runs one read per capability and network
through the TypeScript SDK, with the same two variables.

Generated code (`python/src/blockspace/_generated/`, `*/operations.*`,
`typescript/src/schema.ts`) is never edited by hand. Releasing: `docs/RELEASING.md`.
