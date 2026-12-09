"""The Prism mock of the contract: BLOCKSPACE_MOCK_URL, or one started here
from tools/mock (`just mock-deps` installs it)."""

import os
import socket
import subprocess
import time
from pathlib import Path

import httpx
import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="session")
def mock_url():
    if url := os.environ.get("BLOCKSPACE_MOCK_URL"):
        yield url
        return
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    prism = ROOT / "tools/mock/node_modules/.bin/prism"
    proc = subprocess.Popen(
        [str(prism), "mock", "-h", "127.0.0.1", "-p", str(port), str(ROOT / "contract/platform.openapi.yaml")],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    url = f"http://127.0.0.1:{port}"
    try:
        for _ in range(120):
            try:
                httpx.get(f"{url}/v1/health", timeout=1)
                break
            except httpx.TransportError:
                time.sleep(0.25)
        else:
            raise RuntimeError("the Prism mock did not start")
        yield url
    finally:
        proc.terminate()
        proc.wait(10)
