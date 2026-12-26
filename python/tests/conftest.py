"""Shared by every tier.

- The tiers: each test carries exactly one of the markers unit, integration,
  e2e; `pytest -m <tier>` runs one (`just test-unit` and friends).
- The mainnet guard (mainnet_guard.py): installed before any test runs; a
  mainnet write fails the session.
- unit: the Prism mock of the contract, BLOCKSPACE_MOCK_URL or one started
  here from tools/mock (`just tools` installs it).
- integration and e2e: a live gateway, BLOCKSPACE_BASE_URL and
  BLOCKSPACE_API_KEY; the tests skip when either is unset.
"""

import os
import socket
import subprocess
import time
from pathlib import Path

import httpx
import pytest

import mainnet_guard
from blockspace import Client

ROOT = Path(__file__).resolve().parents[2]
TIERS = ("unit", "integration", "e2e")


def pytest_configure(config):
    mainnet_guard.install()


def pytest_collection_modifyitems(config, items):
    for item in items:
        tiers = [t for t in TIERS if item.get_closest_marker(t)]
        if len(tiers) != 1:
            raise pytest.UsageError(f"{item.nodeid}: needs exactly one tier marker of {TIERS}, has {tiers}")


def pytest_sessionfinish(session, exitstatus):
    if mainnet_guard.violations:
        session.exitstatus = pytest.ExitCode.TESTS_FAILED


def pytest_terminal_summary(terminalreporter):
    for v in mainnet_guard.violations:
        terminalreporter.write_line(f"MAINNET WRITE BLOCKED: {v}", red=True)


@pytest.fixture(scope="session")
def live_client():
    url, key = os.environ.get("BLOCKSPACE_BASE_URL"), os.environ.get("BLOCKSPACE_API_KEY")
    if not url or not key:
        pytest.skip("set BLOCKSPACE_BASE_URL and BLOCKSPACE_API_KEY to run against a live gateway")
    with Client(url, key=key, timeout=60, max_resolve_wait=90) as client:
        yield client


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
