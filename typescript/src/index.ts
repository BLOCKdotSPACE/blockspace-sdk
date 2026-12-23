/**
 * Blockspace platform SDK: the hand-written layer over the types generated
 * from the contract (schema.ts) and the operation map (operations.ts).
 *
 *   const client = new Client({ baseUrl: "https://api.block.space", key: "bs_pub_..." });
 *   const page = await client.btc.mainnet.chain.listBlocks({ limit: 10 });
 *   for await (const block of client.btc.mainnet.chain.listBlocks.iter({ limit: 100 })) { ... }
 *
 * It picks the network (there is no default), sends the key and the optional
 * bearer token, retries `202 resolving` answers after their Retry-After within
 * a bound, follows `next` for paging, and throws BlockspaceError for every
 * error answer.
 *
 * Every call takes an optional last argument, `{ signal, onResponse }`:
 *
 *   const ac = new AbortController();
 *   await client.btc.mainnet.fees.getFees(undefined, { signal: ac.signal });
 *   await client.btc.mainnet.chain.listBlocks({ limit: 1 }, { onResponse: (r) => log(r.status, r.requestId) });
 */
import { OPERATIONS } from "./operations.js";
import type { components, operations } from "./schema.js";

export { OPERATIONS } from "./operations.js";
export type { components, operations, paths } from "./schema.js";
export type Schemas = components["schemas"];

export const NETWORKS = ["mainnet", "testnet4", "signet"] as const;
export type NetworkName = (typeof NETWORKS)[number];
export const KEY_HEADER = "X-Blockspace-Key";

type Ops = typeof OPERATIONS;
export type OperationId = keyof Ops & keyof operations;

// ── types of one operation, from the generated `operations` ────────────────

type Parameters_<K extends OperationId> = operations[K]["parameters"];
// `never` (no such parameters) becomes {}, so it does not swallow the intersection below.
type OrEmpty<T> = [T] extends [never] ? {} : T;
type PathOf<K extends OperationId> = Parameters_<K> extends { path: infer P } ? OrEmpty<Omit<NonNullable<P>, "chain" | "network">> : {};
type QueryOf<K extends OperationId> = Parameters_<K> extends { query?: infer Q } ? OrEmpty<NonNullable<Q>> : {};
type BodyOf<K extends OperationId> = [NonNullable<operations[K]["requestBody"]>] extends [never]
  ? {}
  : operations[K] extends { requestBody: { content: { "application/json": infer B } } }
    ? { body: B }
    : operations[K] extends { requestBody?: { content: { "application/json": infer B } } }
      ? { body?: B }
      : {};
/** Path parameters (other than chain and network), query parameters and `body`, in one object. */
export type ArgsOf<K extends OperationId> = PathOf<K> & QueryOf<K> & BodyOf<K>;
type JsonOf<R> = R extends { content: { "application/json": infer J } } ? J : undefined;
/** The success answer of an operation (its 200 or 201 body). */
export type ResultOf<K extends OperationId> = operations[K]["responses"] extends infer R
  ? R extends { 200: infer A }
    ? JsonOf<A>
    : R extends { 201: infer A }
      ? JsonOf<A>
      : undefined
  : never;
type ItemOf<K extends OperationId> = ResultOf<K> extends { data: (infer I)[] } ? I : never;

/** Status and headers of a successful answer. */
export interface ResponseInfo {
  readonly status: number;
  readonly headers: Headers;
  readonly requestId: string | null;
}

/** Per-call options, the last argument of every call. */
export interface CallOptions {
  /** Aborts this call (the request, `202` retries and paging). */
  signal?: AbortSignal;
  /** Called with the final successful answer's status and headers (each page, when paging). */
  onResponse?: (info: ResponseInfo) => void;
}

type CallArgs<K extends OperationId> = [keyof ArgsOf<K>] extends [never]
  ? [args?: Record<string, never>, options?: CallOptions]
  : {} extends ArgsOf<K>
    ? [args?: ArgsOf<K>, options?: CallOptions]
    : [args: ArgsOf<K>, options?: CallOptions];

/** One operation: call it for one answer. */
export type Method<K extends OperationId> = ((...args: CallArgs<K>) => Promise<ResultOf<K>>) &
  (Ops[K]["paged"] extends true
    ? {
        /** Every page, following `next` until it is null. */
        pages(...args: CallArgs<K>): AsyncGenerator<ResultOf<K>>;
        /** The items (`data`) of every page. */
        iter(...args: CallArgs<K>): AsyncGenerator<ItemOf<K>>;
      }
    : {});

type GroupName = Ops[keyof Ops]["group"];
type InGroup<G extends GroupName, Scoped extends boolean, Net> = {
  [K in OperationId as Ops[K]["group"] extends G
    ? Ops[K]["scoped"] extends Scoped
      ? [Net] extends ["mainnet"]
        ? Ops[K]["testOnly"] extends true
          ? never
          : K
        : K
      : never
    : never]: Method<K>;
};
type ScopedGroup = Exclude<GroupName, "platform">;
type TestOnlyGroup = { [K in OperationId]: Ops[K]["testOnly"] extends true ? Ops[K]["group"] : never }[OperationId];
/** One `<chain>/<network>`: its capabilities. `inscribe` exists on test networks only. */
export type NetworkApi<Net extends NetworkName> = {
  [G in ScopedGroup as Net extends "mainnet" ? (G extends TestOnlyGroup ? never : G) : G]: InGroup<G, true, Net>;
} & {
  readonly chainName: "btc";
  readonly name: Net;
  /** Build unsigned inscription PSBTs (see PsbtPlan). */
  psbtPlan(request: Schemas["PsbtInscriptionRequest"]): Promise<PsbtPlan>;
};

// ── errors ─────────────────────────────────────────────────────────────────

/**
 * An error answer: `{"error": {"code", "message", "request_id", "details"?}}`. Branch on `code`.
 * Status 0 is the SDK's own refusal (`invalid_next`), not an answer.
 */
export class BlockspaceError extends Error {
  constructor(
    readonly status: number,
    readonly code: string,
    message: string,
    readonly requestId: string | null = null,
    readonly details: Record<string, unknown> = {},
    /** Seconds, when the answer carried Retry-After (429, 503, 202). */
    readonly retryAfter: number | null = null,
  ) {
    super(`${status} ${code}: ${message}${requestId ? ` (request ${requestId})` : ""}`);
    this.name = "BlockspaceError";
  }
}

/** The read was still `202 resolving` when `maxResolveWait` ran out. */
export class ResolvingTimeout extends BlockspaceError {
  constructor(requestId: string | null, waited: number, retryAfter: number | null) {
    super(202, "resolving", `still resolving after ${waited}s of retries`, requestId, {}, retryAfter);
    this.name = "ResolvingTimeout";
  }
}

// ── the client ─────────────────────────────────────────────────────────────

export interface ClientOptions {
  baseUrl: string;
  /** A publishable (`bs_pub_`) or secret (`bs_sec_`) key; legacy `bs_pk_` / `bs_sk_` keys still work. Secret keys never belong in a browser. */
  key?: string;
  /** The end user's token, sent as `Authorization: Bearer` on `inscribe` routes only. */
  userToken?: string;
  /** A staff developer's Authentik token, sent as `Authorization: Bearer` on `/v1/keys` only. */
  staffToken?: string;
  /** Per-request timeout in milliseconds. Default 30000. */
  timeoutMs?: number;
  /** Total seconds to keep retrying a `202 resolving` read. Default 60. */
  maxResolveWait?: number;
  /** Defaults to the global fetch. */
  fetch?: typeof fetch;
  /** Defaults to setTimeout; injectable for tests. */
  sleep?: (seconds: number) => Promise<void>;
}

export class Client {
  readonly btc: {
    readonly mainnet: NetworkApi<"mainnet">;
    readonly testnet4: NetworkApi<"testnet4">;
    readonly signet: NetworkApi<"signet">;
    /** The network by name, for code that reads it from configuration. */
    network<N extends NetworkName>(name: N): NetworkApi<N>;
  };
  /** Contract, health and API keys (no network). */
  readonly platform: InGroup<"platform", false, never>;

  // Private, so logging the client never prints the key or a token.
  readonly #options: ClientOptions;

  constructor(options: ClientOptions) {
    if (!options.baseUrl) throw new TypeError("baseUrl is required");
    this.#options = { ...options };
    if (/^bs_(sec|sk)_/.test(options.key ?? "") && typeof (globalThis as { document?: unknown }).document !== "undefined") {
      console.warn("blockspace: a secret key (bs_sec_, or legacy bs_sk_) in a browser; use a publishable key (bs_pub_) there");
    }
    const network = <N extends NetworkName>(name: N): NetworkApi<N> => {
      if (!(NETWORKS as readonly string[]).includes(name)) {
        throw new TypeError(`unknown network ${JSON.stringify(name)}; one of ${NETWORKS.join(", ")}`);
      }
      return networkApi(this, "btc", name);
    };
    this.btc = {
      mainnet: network("mainnet"),
      testnet4: network("testnet4"),
      signet: network("signet"),
      network,
    };
    this.platform = group(this, "platform", null, null) as InGroup<"platform", false, never>;
  }

  /** A client like this one that acts for another end user. */
  withUserToken(userToken: string): Client {
    return new Client({ ...this.#options, userToken });
  }

  /** Low-level: one operation by its contract id. */
  async call<K extends OperationId>(
    id: K,
    args: ArgsOf<K> | undefined,
    chain: string | null,
    network: NetworkName | null,
    options?: CallOptions,
  ): Promise<ResultOf<K>> {
    const op: OperationInfo = OPERATIONS[id];
    const rest: Record<string, unknown> = { ...(args ?? {}) };
    const body = rest["body"];
    delete rest["body"];
    let path = op.path;
    if (chain !== null && network !== null) {
      path = path.replace("{chain}", chain).replace("{network}", network);
    }
    for (const name of op.pathParams) {
      const value = rest[name];
      if (value === undefined || value === null) throw new TypeError(`${id}: ${name} is required`);
      path = path.replace(`{${name}}`, encodeURIComponent(String(value)));
      delete rest[name];
    }
    const query = new URLSearchParams();
    for (const [name, value] of Object.entries(rest)) {
      if (value === undefined || value === null) continue;
      for (const v of Array.isArray(value) ? value : [value]) query.append(name, String(v));
    }
    const qs = query.toString();
    return (await this.request(op, qs ? `${path}?${qs}` : path, body, options)) as ResultOf<K>;
  }

  /** Low-level: GET a `next` link with an operation's credentials. */
  async follow<K extends OperationId>(id: K, next: string, options?: CallOptions): Promise<ResultOf<K>> {
    // `next` is a path on this API; anything else could carry the key elsewhere.
    if (!next.startsWith("/") || next.startsWith("//")) {
      throw new BlockspaceError(0, "invalid_next", `refusing to follow next=${JSON.stringify(next.slice(0, 100))}: not a path`);
    }
    return (await this.request(OPERATIONS[id], next, undefined, options)) as ResultOf<K>;
  }

  private async request(op: OperationInfo, pathAndQuery: string, body: unknown, options?: CallOptions): Promise<unknown> {
    const o = this.#options;
    const fetch_ = o.fetch ?? globalThis.fetch;
    const signal = options?.signal;
    // The default wait ends as soon as the caller aborts; an injected sleep is the caller's own.
    const sleep =
      o.sleep ??
      ((s: number) =>
        new Promise<void>((resolve, reject) => {
          const onAbort = () => (clearTimeout(timer), reject(signal!.reason));
          const timer = setTimeout(() => (signal?.removeEventListener("abort", onAbort), resolve()), s * 1000);
          signal?.addEventListener("abort", onAbort, { once: true });
        }));
    const maxWait = o.maxResolveWait ?? 60;
    // Each route gets only the credentials its contract security names.
    const headers: Record<string, string> = { accept: "application/json" };
    if (op.keyed && o.key) headers[KEY_HEADER] = o.key;
    const token = op.bearer === "user" ? o.userToken : op.bearer === "staff" ? o.staffToken : undefined;
    if (token) headers["authorization"] = `Bearer ${token}`;
    if (body !== undefined) headers["content-type"] = "application/json";
    const url = o.baseUrl.replace(/\/+$/, "") + pathAndQuery;
    let waited = 0;
    for (let attempt = 0; attempt < MAX_RESOLVE_ATTEMPTS; attempt++) {
      options?.signal?.throwIfAborted();
      const response = await fetch_(url, {
        method: op.method.toUpperCase(),
        headers,
        body: body === undefined ? undefined : JSON.stringify(body),
        // A redirect would carry X-Blockspace-Key to wherever it points.
        redirect: "error",
        signal: anySignal(AbortSignal.timeout(o.timeoutMs ?? 30000), options?.signal),
      });
      const retryAfter = parseRetryAfter(response.headers.get("retry-after"));
      if (response.status === 202) {
        await response.body?.cancel();
        const wait = Math.max(retryAfter ?? 1, 1);
        if (waited + wait > maxWait) throw new ResolvingTimeout(response.headers.get("x-request-id"), waited, retryAfter);
        await sleep(wait);
        options?.signal?.throwIfAborted();
        waited += wait;
        continue;
      }
      const text = await response.text();
      if (response.status >= 400) throw errorFrom(response, text, retryAfter);
      options?.onResponse?.({ status: response.status, headers: response.headers, requestId: response.headers.get("x-request-id") });
      if (!text) return undefined;
      try {
        return JSON.parse(text);
      } catch {
        throw new BlockspaceError(response.status, "invalid_response", "the answer is not JSON", response.headers.get("x-request-id"));
      }
    }
    throw new ResolvingTimeout(null, waited, null);
  }
}

export type OperationInfo = {
  readonly group: string;
  readonly method: string;
  readonly path: string;
  readonly scoped: boolean;
  readonly testOnly: boolean;
  readonly keyed: boolean;
  readonly bearer: "user" | "staff" | null;
  readonly pathParams: readonly string[];
  readonly paged: boolean;
  readonly body: boolean;
};

/** A 202 is retried at least a second apart and at most this many times, besides the maxResolveWait bound. */
const MAX_RESOLVE_ATTEMPTS = 30;

/** One signal that aborts when either does; AbortSignal.any is missing before Node 20. */
function anySignal(a: AbortSignal, b?: AbortSignal): AbortSignal {
  if (!b) return a;
  if (typeof AbortSignal.any === "function") return AbortSignal.any([a, b]);
  const c = new AbortController();
  for (const s of [a, b]) {
    if (s.aborted) {
      c.abort(s.reason);
      break;
    }
    s.addEventListener("abort", () => c.abort(s.reason), { once: true });
  }
  return c.signal;
}

/** Seconds from Retry-After (delta-seconds or HTTP-date), or null. */
function parseRetryAfter(raw: string | null): number | null {
  if (raw === null || raw.trim() === "") return null;
  const n = Number(raw.trim());
  const seconds = Number.isNaN(n) ? (Date.parse(raw) - Date.now()) / 1000 : n;
  return Number.isFinite(seconds) ? Math.max(seconds, 0) : null;
}

function errorFrom(response: Response, text: string, retryAfter: number | null): BlockspaceError {
  const requestId = response.headers.get("x-request-id");
  try {
    const { error } = JSON.parse(text) as { error: { code: string; message: string; request_id?: string; details?: Record<string, unknown> } };
    if (typeof error?.code === "string") {
      return new BlockspaceError(response.status, error.code, String(error.message), error.request_id ?? requestId, error.details ?? {}, retryAfter);
    }
  } catch {
    // not the envelope (a proxy in between, say): keep what there is
  }
  return new BlockspaceError(response.status, `http_${response.status}`, text.slice(0, 200), requestId, {}, retryAfter);
}

function method<K extends OperationId>(client: Client, id: K, chain: string | null, network: NetworkName | null): Method<K> {
  const call = (args?: ArgsOf<K>, options?: CallOptions) => client.call(id, args, chain, network, options);
  if (!OPERATIONS[id].paged) return call as unknown as Method<K>;
  async function* pages(args?: ArgsOf<K>, options?: CallOptions): AsyncGenerator<ResultOf<K>> {
    let page = await call(args, options);
    const seen = new Set<string>();
    for (;;) {
      yield page;
      const next = (page as unknown as { next?: string | null }).next;
      if (typeof next !== "string" || next === "") return;
      if (seen.has(next)) throw new BlockspaceError(0, "invalid_next", `the server repeated next=${JSON.stringify(next.slice(0, 100))}`);
      seen.add(next);
      page = await client.follow(id, next, options);
    }
  }
  async function* iter(args?: ArgsOf<K>, options?: CallOptions): AsyncGenerator<ItemOf<K>> {
    for await (const page of pages(args, options)) yield* (page as unknown as { data: ItemOf<K>[] }).data;
  }
  return Object.assign(call, { pages, iter }) as unknown as Method<K>;
}

function group(client: Client, name: string, chain: string | null, network: NetworkName | null): Record<string, unknown> {
  const out: Record<string, unknown> = {};
  for (const id of Object.keys(OPERATIONS) as OperationId[]) {
    const op: OperationInfo = OPERATIONS[id];
    if (op.group !== name || op.scoped !== (chain !== null)) continue;
    if (op.testOnly && network === "mainnet") continue;
    out[id] = method(client, id, chain, network);
  }
  return out;
}

function networkApi<N extends NetworkName>(client: Client, chain: "btc", network: N): NetworkApi<N> {
  const api: Record<string, unknown> = { chainName: chain, name: network };
  for (const op of Object.values(OPERATIONS) as OperationInfo[]) {
    if (!op.scoped || api[op.group] !== undefined) continue;
    const g = group(client, op.group, chain, network);
    if (Object.keys(g).length > 0) api[op.group] = g;
  }
  const self = api as unknown as NetworkApi<N>;
  api["psbtPlan"] = async (request: Schemas["PsbtInscriptionRequest"]) =>
    new PsbtPlan(api as unknown as PsbtPlan["network"], await client.call("buildInscriptionPsbts", { body: request }, chain, network));
  return self;
}

// ── client-signed inscribing ───────────────────────────────────────────────

/**
 * The app's wallet: takes the unsigned base64 PSBTs in broadcast order (the
 * commit, then one reveal per item) and returns one finalized PSBT (base64)
 * or signed raw transaction (hex) each, in the same order. The SDK never
 * sees a private key.
 */
export type Signer = (unsignedPsbts: string[], plan: PsbtPlan) => string[] | Promise<string[]>;

const HEX = /^(?:[0-9a-fA-F]{2})+$/;

/**
 *   const plan = await client.btc.testnet4.psbtPlan(request);
 *   plan.totalFeeSats;                       // commit fee + every reveal fee
 *   const signed = await plan.sign(wallet);  // the app signs
 *   await plan.broadcast(signed);            // commit first, then the reveals
 */
export class PsbtPlan {
  constructor(
    readonly network: { broadcast: { broadcastTransactions: Method<"broadcastTransactions"> } },
    readonly plan: Schemas["PsbtInscriptionPlan"],
  ) {}

  /** Every fee the inscription pays: the commit fee plus all reveal fees. */
  get totalFeeSats(): number {
    return this.plan.totals.commit_fee_sats + this.plan.totals.reveal_fees_sats;
  }

  get requiredSats(): number {
    return this.plan.totals.required_sats;
  }

  /** Base64 PSBTs in broadcast order: the commit, then each reveal. */
  get unsignedPsbts(): string[] {
    return [this.plan.commit.psbt, ...this.plan.reveals.map((r) => r.psbt)];
  }

  get inscriptionIds(): string[] {
    return this.plan.reveals.map((r) => r.inscription_id);
  }

  async sign(signer: Signer): Promise<string[]> {
    const unsigned = this.unsignedPsbts;
    const signed = await signer([...unsigned], this);
    if (signed.length !== unsigned.length) {
      throw new TypeError(`signer returned ${signed.length} transactions for ${unsigned.length} PSBTs`);
    }
    return signed;
  }

  /** Broadcast signed transactions (hex) or finalized PSBTs (base64), in order. */
  broadcast(signed: string[]): Promise<Schemas["BroadcastResult"]> {
    const transactions = signed.map((s) => (HEX.test(s) ? { hex: s } : { psbt: s }));
    return this.network.broadcast.broadcastTransactions({ body: { transactions } });
  }
}
