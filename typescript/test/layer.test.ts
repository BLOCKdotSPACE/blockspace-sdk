// Network selection, retries, paging and errors, with a scripted fetch.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BlockspaceError, Client, OPERATIONS, ResolvingTimeout } from "../src/index.js";

type Answer = [number, unknown, Record<string, string>?];
const META = { as_of_height: 1, freshness: [], total: null };
const block = (height: number) => ({ height, hash: "00".repeat(32), parent_hash: "00".repeat(32), seen_at: "2026-12-09T21:14:02Z" });
const RESOLVING: Answer = [202, { status: "resolving", retry_after: 3, request_id: "r" }, { "Retry-After": "3" }];
const EMPTY: Answer = [200, { ...META, data: [], next: null }];

function scripted(...answers: Answer[]) {
  return scriptedWith({}, ...answers);
}

function scriptedWith(extra: { staffToken?: string; maxResolveWait?: number }, ...answers: Answer[]) {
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
    ...extra,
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

test("credentials only where the contract asks", async () => {
  const { client, seen } = scriptedWith({ staffToken: "staff-jwt" }, [200, { status: "ok" }], [200, { data: [], next: null }]);
  await client.platform.getHealth();
  assert.equal(header(seen[0]!.init, "X-Blockspace-Key"), undefined);
  assert.equal(header(seen[0]!.init, "authorization"), undefined);
  await client.platform.listKeys();
  assert.equal(header(seen[1]!.init, "authorization"), "Bearer staff-jwt"); // the staff token, not the user's
  assert.equal(header(seen[1]!.init, "X-Blockspace-Key"), undefined);
  assert.equal(seen[1]!.init.redirect, "error");
});

test("next must be a path", async () => {
  for (const bad of ["https://evil.example/steal", "//evil.example/steal", "v1/x"]) {
    const { client, seen } = scripted([200, { ...META, data: [block(1)], next: bad }]);
    await assert.rejects(
      (async () => { for await (const _ of client.btc.mainnet.chain.listBlocks.iter()) void _; })(),
      (e: unknown) => e instanceof BlockspaceError && e.code === "invalid_next",
    );
    assert.equal(seen.length, 1);
  }
});

test("a repeated next stops", async () => {
  const next = "/v1/btc/mainnet/chain/blocks?cursor=same";
  const { client } = scripted([200, { ...META, data: [block(2)], next }], [200, { ...META, data: [block(1)], next }]);
  await assert.rejects((async () => { for await (const _ of client.btc.mainnet.chain.listBlocks.iter()) void _; })(), BlockspaceError);
});

for (const value of ["0", "nan", "-5", "Wed, 21 Oct 2015 07:28:00 GMT"]) {
  test(`Retry-After ${value} is still bounded`, async () => {
    const odd: Answer = [202, { status: "resolving", retry_after: 1, request_id: "r" }, { "Retry-After": value }];
    const { client, sleeps } = scripted(...Array.from({ length: 40 }, () => odd));
    await assert.rejects(client.btc.mainnet.analytics.listLandmarks(), ResolvingTimeout);
    assert.ok(sleeps.every((s) => s >= 1) && sleeps.reduce((a, b) => a + b, 0) <= 10);
  });
}

test("a non-JSON success is an error", async () => {
  const { client } = scripted([200, "<html>"]);
  await assert.rejects(client.btc.mainnet.fees.getFees(), (e: unknown) => e instanceof BlockspaceError && e.code === "invalid_response");
});

test("type-level: no body where the contract has none", () => {
  const { client } = scripted();
  // @ts-expect-error getHealth takes no body
  void (() => client.platform.getHealth({ body: { junk: 1 } }));
});

test("a call can be aborted", async () => {
  const fetch_ = (_u: unknown, init?: RequestInit) =>
    new Promise<Response>((_, reject) => init!.signal!.addEventListener("abort", () => reject(init!.signal!.reason)));
  const client = new Client({ baseUrl: "http://sdk.test", key: "bs_pub_k", fetch: fetch_ as typeof fetch });
  const ac = new AbortController();
  const p = client.btc.mainnet.fees.getFees(undefined, { signal: ac.signal });
  ac.abort();
  await assert.rejects(p, (e: unknown) => (e as Error).name === "AbortError");
});

test("an already-aborted signal sends nothing", async () => {
  const { client, seen } = scripted(EMPTY);
  await assert.rejects(client.btc.mainnet.fees.getFees(undefined, { signal: AbortSignal.abort() }), (e: unknown) => (e as Error).name === "AbortError");
  assert.equal(seen.length, 0);
});

test("operation table exported", () => {
  assert.equal(OPERATIONS.getBlock.method, "get");
  assert.equal(OPERATIONS.getBlock.path, "/v1/{chain}/{network}/chain/blocks/{block}");
  assert.equal(OPERATIONS.listBatches.testOnly, true);
  assert.equal(OPERATIONS.getHealth.keyed, false);
});

test("response metadata", async () => {
  const { client } = scripted([200, { ...META, data: [], next: null }, { "X-Request-Id": "req_9" }]);
  let info: { status: number; requestId: string | null; headers: Headers } | undefined;
  await client.btc.mainnet.chain.listBlocks({ limit: 1 }, { onResponse: (i) => (info = i) });
  assert.equal(info!.status, 200);
  assert.equal(info!.requestId, "req_9");
  assert.equal(info!.headers.get("x-request-id"), "req_9");
});

test("maxResolveWait 0 surfaces resolving at once", async () => {
  const { client, sleeps } = scriptedWith({ maxResolveWait: 0 }, RESOLVING);
  await assert.rejects(client.btc.mainnet.analytics.listLandmarks(), (e: unknown) => e instanceof ResolvingTimeout && e.retryAfter === 3);
  assert.deepEqual(sleeps, []);
});

test("legacy secret key warns in a browser", () => {
  const g = globalThis as { document?: unknown };
  const warn = console.warn;
  const warnings: unknown[] = [];
  g.document = {};
  console.warn = (m: unknown) => void warnings.push(m);
  try {
    new Client({ baseUrl: "http://x", key: "bs_sk_x" });
  } finally {
    console.warn = warn;
    delete g.document;
  }
  assert.equal(warnings.length, 1);
});

test("an abort during a 202 wait ends the call at once", async () => {
  const client = new Client({ baseUrl: "http://sdk.test/", key: "bs_pub_k", fetch: (async () => new Response(JSON.stringify(RESOLVING[1]), { status: 202, headers: { "Retry-After": "30" } })) as typeof fetch });
  const ac = new AbortController();
  const p = client.btc.mainnet.analytics.listLandmarks(undefined, { signal: ac.signal });
  setTimeout(() => ac.abort(), 20);
  const t0 = Date.now();
  await assert.rejects(p, (e: unknown) => (e as Error).name === "AbortError");
  assert.ok(Date.now() - t0 < 5000);
});
