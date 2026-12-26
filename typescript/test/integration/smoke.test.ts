// Smoke test of the reads against a live gateway, one per capability and network:
// BLOCKSPACE_BASE_URL and BLOCKSPACE_API_KEY (skipped when unset). Reads only.
// A `404 capability_unavailable` or `501 not_available` is the contract's
// "not offered on this network" and skips. Not part of `npm test`.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BlockspaceError, Client } from "../../src/index.js";

const baseUrl = process.env.BLOCKSPACE_BASE_URL;
const key = process.env.BLOCKSPACE_API_KEY;
const skip = baseUrl && key ? false : "set BLOCKSPACE_BASE_URL and BLOCKSPACE_API_KEY to run against a live gateway";
const client = new Client({ baseUrl: baseUrl ?? "http://unset.invalid", key, timeoutMs: 60_000, maxResolveWait: 90 });
const NOT_OFFERED = new Set(["404 capability_unavailable", "501 not_available"]);

for (const name of ["mainnet", "testnet4", "signet"] as const) {
  const net = client.btc.network(name);
  const reads: Record<string, () => Promise<unknown>> = {
    "chain.listBlocks": async () => assert.ok(Array.isArray((await net.chain.listBlocks({ limit: 1 })).data)),
    "analytics.getAnalyticsSummary": async () => assert.ok((await net.analytics.getAnalyticsSummary()).data),
    "wallet.getTipHeader": async () => assert.ok((await net.wallet.getTipHeader()).data.height > 0),
    "fees.getFees": async () => assert.ok((await net.fees.getFees()).data),
  };
  for (const [read, run] of Object.entries(reads)) {
    test(`${name} ${read}`, { skip }, async (t) => {
      try {
        await run();
      } catch (e) {
        if (e instanceof BlockspaceError && NOT_OFFERED.has(`${e.status} ${e.code}`)) return t.skip(e.message);
        throw e;
      }
    });
  }
}
