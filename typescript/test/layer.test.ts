// Network selection, retries, paging and errors, with a scripted fetch.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BlockspaceError, Client, ResolvingTimeout } from "../src/index.js";

type Answer = [number, unknown, Record<string, string>?];
const META = { as_of_height: 1, freshness: [], total: null };
const block = (height: number) => ({ height, hash: "00".repeat(32), parent_hash: "00".repeat(32), seen_at: "2026-12-09T21:14:02Z" });
const RESOLVING: Answer = [202, { status: "resolving", retry_after: 3, request_id: "r" }, { "Retry-After": "3" }];
const EMPTY: Answer = [200, { ...META, data: [], next: null }];

function scripted(...answers: Answer[]) {
  const seen: { url: URL; init: RequestInit }[] = [];
  const sleeps: number[] = [];
  const fetch_ = async (url: string | URL | Request, init?: RequestInit) => {
    seen.push({ url: new URL(String(url)), init: init ?? {} });
    const [status, body, headers] = answers.shift()!;
    return new Response(typeof body === "string" ? body : JSON.stringify(body), {
      status,
      headers: { "content-type": "application/json", ...(headers ?? {}) },
    });
  };
  const client = new Client({
    baseUrl: "http://sdk.test/",
    key: "bs_pub_k",
    userToken: "tok",
    maxResolveWait: 10,
    fetch: fetch_ as typeof fetch,
    sleep: async (s) => void sleeps.push(s),
  });
  return { client, seen, sleeps };
}
const header = (init: RequestInit, name: string) => (init.headers as Record<string, string>)[name];

test("no default network; inscribe only on test networks", () => {
  const { client } = scripted();
  assert.equal((client as unknown as Record<string, unknown>)["chain"], undefined);
  assert.throws(() => client.btc.network("regtest" as "signet"), TypeError);
  assert.equal(client.btc.network("signet").name, "signet");
  assert.equal((client.btc.mainnet as unknown as Record<string, unknown>)["inscribe"], undefined);
  assert.ok(client.btc.testnet4.inscribe.listBatches);
  // @ts-expect-error inscribe does not exist on mainnet, at the type level too
  void client.btc.mainnet.inscribe;
  // @ts-expect-error getBlock needs `block`
  void (() => client.btc.mainnet.chain.getBlock());
});

test("path, query and headers", async () => {
  const { client, seen } = scripted(EMPTY, EMPTY);
  await client.btc.testnet4.chain.listBlocks({ limit: 5 });
  assert.equal(seen[0]!.url.pathname, "/v1/btc/testnet4/chain/blocks");
  assert.equal(seen[0]!.url.searchParams.get("limit"), "5");
  assert.equal(header(seen[0]!.init, "X-Blockspace-Key"), "bs_pub_k");
  assert.equal(header(seen[0]!.init, "authorization"), undefined); // the bearer goes only where it is asked for
  await client.btc.signet.inscribe.listBatches();
  assert.equal(header(seen[1]!.init, "authorization"), "Bearer tok");
});

test("path parameters are encoded", async () => {
  const { client, seen } = scripted([200, { ...META, data: block(1) }]);
  await client.btc.mainnet.chain.getBlock({ block: "a/b" });
  assert.equal(seen[0]!.url.pathname, "/v1/btc/mainnet/chain/blocks/a%2Fb");
});

test("withUserToken", async () => {
  const { client, seen } = scripted(EMPTY);
  await client.withUserToken("other").btc.signet.inscribe.listBatches();
  assert.equal(header(seen[0]!.init, "authorization"), "Bearer other");
});

test("retries 202 after Retry-After", async () => {
  const { client, seen, sleeps } = scripted(RESOLVING, RESOLVING, EMPTY);
  await client.btc.mainnet.analytics.listLandmarks();
  assert.equal(seen.length, 3);
  assert.deepEqual(sleeps, [3, 3]);
});

test("the retry is bounded", async () => {
  const { client, seen, sleeps } = scripted(RESOLVING, RESOLVING, RESOLVING, RESOLVING, EMPTY);
  await assert.rejects(client.btc.mainnet.analytics.listLandmarks(), ResolvingTimeout);
  assert.equal(seen.length, 4);
  assert.ok(sleeps.reduce((a, b) => a + b, 0) <= 10);
});

test("pagination follows next until null", async () => {
  const { client, seen } = scripted(
    [200, { ...META, data: [block(3), block(2)], next: "/v1/btc/mainnet/chain/blocks?limit=2&cursor=c1" }],
    RESOLVING,
    [200, { ...META, data: [block(1)], next: null }],
  );
  const heights: number[] = [];
  for await (const b of client.btc.mainnet.chain.listBlocks.iter({ limit: 2 })) heights.push(b.height);
  assert.deepEqual(heights, [3, 2, 1]);
  assert.equal(seen[1]!.url.searchParams.get("cursor"), "c1");
  assert.equal(header(seen[1]!.init, "X-Blockspace-Key"), "bs_pub_k");
});

test("error envelope fields", async () => {
  const { client } = scripted([429, { error: { code: "rate_limited", message: "slow down", request_id: "req_1", details: { limit: 5 } } }, { "Retry-After": "7" }]);
  await assert.rejects(client.btc.mainnet.fees.getFees(), (e: unknown) => {
    assert.ok(e instanceof BlockspaceError);
    assert.deepEqual([e.status, e.code, e.requestId, e.details, e.retryAfter], [429, "rate_limited", "req_1", { limit: 5 }, 7]);
    return true;
  });
});

test("an error without the envelope", async () => {
  const { client } = scripted([502, "bad gateway"]);
  await assert.rejects(client.btc.mainnet.fees.getFees(), (e: unknown) => e instanceof BlockspaceError && e.code === "http_502");
});
