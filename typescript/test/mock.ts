// The Prism mock of the contract: BLOCKSPACE_MOCK_URL, or one started here from tools/mock.
import { spawn, type ChildProcess } from "node:child_process";
import { createServer } from "node:net";
import { fileURLToPath } from "node:url";
import { resolve } from "node:path";

const root = resolve(fileURLToPath(import.meta.url), "../../../..");

export async function startMock(): Promise<{ url: string; stop: () => void }> {
  const fromEnv = process.env["BLOCKSPACE_MOCK_URL"];
  if (fromEnv) return { url: fromEnv, stop: () => {} };
  const port = await new Promise<number>((ok) => {
    const s = createServer().listen(0, "127.0.0.1", () => {
      const p = (s.address() as { port: number }).port;
      s.close(() => ok(p));
    });
  });
  const proc: ChildProcess = spawn(
    resolve(root, "tools/mock/node_modules/.bin/prism"),
    ["mock", "-h", "127.0.0.1", "-p", String(port), resolve(root, "contract/platform.openapi.yaml")],
    { stdio: "ignore" },
  );
  const url = `http://127.0.0.1:${port}`;
  for (let i = 0; i < 120; i++) {
    try {
      await fetch(`${url}/v1/health`);
      return { url, stop: () => proc.kill() };
    } catch {
      await new Promise((r) => setTimeout(r, 250));
    }
  }
  proc.kill();
  throw new Error("the Prism mock did not start");
}
