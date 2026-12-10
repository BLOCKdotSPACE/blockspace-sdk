// One call per capability against the mock, through the network selector.
import { after, before, test } from "node:test";
import assert from "node:assert/strict";
import { BlockspaceError, Client, type Schemas } from "../src/index.js";
import { startMock } from "./mock.js";

const PSBT_REQUEST: Schemas["PsbtInscriptionRequest"] = {
  items: [
    {
      content: "SGVsbG8sIEJsb2Nrc3BhY2Uh",
      content_type: "text/plain;charset=utf-8",
      recipient_address: "tb1plr5908qjdayaa5ehcxwy7hcur9glqafpvtt2v8c2nc24s4v5899seky47r",
    },
  ],
  fee_rate: 2.5,
  postage_sats: 546,
  reveal_public_key: "466d7fcae563e5cb09a0d1870bb580344804617879a14949cf22285f1bae3f27",
  funding: {
    inputs: [
      {
        txid: "3b7d0e6c9f1a2b4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4",
        vout: 1,
        value_sats: 25000,
        script_pubkey: "51202a64b1ee3375f3bb4b367b8cb8384a47f73cf231717f827c6c6fbbf5aecf0c36",
        tap_internal_key: "4f355bdcb7cc0af728ef3cceb9615d90684bb5b2ca5f859ab0f0b704075871aa",
      },
    ],
    change_address: "tb1p9fjtrm3nwhemkjek0wxtswz2glmneu33w9lcylrvd7alttk0psmqds9pcj",
  },
};
const ADDRESS = "bc1p5cyxnuxmeuwuvkwfem96lqzszd02n6xdcjrs20cac6yqjjwudpxqzhw5jh";

let mock: Awaited<ReturnType<typeof startMock>>;
let client: Client;
before(async () => {
  mock = await startMock();
  client = new Client({ baseUrl: mock.url, key: "bs_sec_test", userToken: "user-token", staffToken: "staff-token" });
});
after(() => mock.stop());

test("platform", async () => {
  assert.ok(await client.platform.getHealth());
  assert.ok(Array.isArray((await client.platform.listKeys()).data));
});

test("chain", async () => {
  const page = await client.btc.mainnet.chain.listBlocks({ limit: 1 });
  assert.ok(page.data[0]!.height > 0);
  assert.ok(page.next?.startsWith("/v1/btc/mainnet/chain/blocks"));
});

test("analytics", async () => {
  assert.ok((await client.btc.mainnet.analytics.getAnalyticsSummary()).data);
});

test("wallet", async () => {
  assert.ok((await client.btc.mainnet.wallet.getAddressBalance({ address: ADDRESS })).data);
  assert.ok(await client.btc.testnet4.wallet.checkOutpoints({ body: { outpoints: ["3b7d0e6c9f1a2b4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f8091a2b3c4:1"] } }));
});

test("fees", async () => {
  assert.ok((await client.btc.signet.fees.getFees()).data);
  assert.ok((await client.btc.testnet4.psbt.estimateInscriptionPsbts({ body: { items: PSBT_REQUEST.items, fee_rate: 2.5 } })).required_sats >= 0);
});

test("inscribe on a test network", async () => {
  assert.ok(await client.btc.signet.inscribe.getInscribeUser());
});

test("psbt and broadcast", async () => {
  const plan = await client.btc.testnet4.psbtPlan(PSBT_REQUEST);
  const t = plan.plan.totals;
  assert.equal(plan.totalFeeSats, t.commit_fee_sats + t.reveal_fees_sats);
  assert.equal(plan.unsignedPsbts.length, 1 + plan.plan.reveals.length);
  let seen: string[] = [];
  const signed = await plan.sign(async (unsigned) => {
    seen = unsigned;
    return ["00".repeat(10), ...unsigned.slice(1)];
  });
  assert.deepEqual(seen, plan.unsignedPsbts);
  const result = await plan.broadcast(signed);
  assert.ok(["accepted", "already_known"].includes(result.results[0]!.status));
  await assert.rejects(plan.sign(() => []), TypeError);
});

test("error envelope", async () => {
  const anonymous = new Client({ baseUrl: mock.url });
  await assert.rejects(anonymous.btc.mainnet.chain.listBlocks(), (e: unknown) => {
    assert.ok(e instanceof BlockspaceError);
    assert.equal(e.status, 401);
    assert.ok(e.code && e.requestId);
    return true;
  });
  assert.ok(await anonymous.platform.getHealth()); // open route, no key
});
