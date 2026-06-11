#!/usr/bin/env python3
"""Forced-failure abort policy: 3 consecutive failures → AbortRun → non-zero exit.

Uses an injected always-failing client so the policy is tested deterministically
with no network.
"""
import datetime
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kiwi_enricher import config, orchestrate  # noqa: E402
from kiwi_enricher.mcp_client import MCPError  # noqa: E402
from kiwi_enricher.windows import compute_window  # noqa: E402


class FakeFailingClient:
    """connect/init succeed (so the contract gate passes); every call fails."""

    def __init__(self, *a, **k):
        pass

    def connect_and_verify(self, *a, **k):
        return {"serverInfo": {"name": "fake", "version": "0"}}, [], "fakehash000000"

    def initialize(self, *a, **k):
        return {}

    def initialized(self, *a, **k):
        return None

    def jitter_sleep(self):
        return None

    def search_flight_text(self, *a, **k):
        raise MCPError("forced failure (test)")


def test_fire_calls_aborts_after_threshold():
    cfg = config.load()
    window = compute_window(cfg, today=datetime.date(2026, 6, 4))
    with tempfile.TemporaryDirectory() as d:
        corr = [cfg.corridor("BKK")]  # Tier 2 — legacy path
        specs, _man = orchestrate.build_specs_and_manifests(cfg, window, corr, d)
        try:
            orchestrate.fire_calls(cfg, window, specs, client_factory=lambda c: FakeFailingClient())
            assert False, "expected AbortRun"
        except orchestrate.AbortRun as e:
            assert "consecutive" in str(e)


def test_main_returns_abort_exit_code():
    cfg = config.load()
    # Patch the client the default factory builds + redirect runs.log to a temp file.
    orig_client = orchestrate.KiwiMCPClient
    orig_runs = orchestrate.RUNS_LOG
    with tempfile.TemporaryDirectory() as d:
        orchestrate.KiwiMCPClient = FakeFailingClient
        orchestrate.RUNS_LOG = os.path.join(d, "runs.log")
        try:
            rc = orchestrate.main(["--corridor", "BKK", "--dry-run", "--run-dir", os.path.join(d, "run")])
        finally:
            orchestrate.KiwiMCPClient = orig_client
            orchestrate.RUNS_LOG = orig_runs
        assert rc == orchestrate.EXIT_ABORT, f"expected EXIT_ABORT ({orchestrate.EXIT_ABORT}), got {rc}"
        assert rc != 0
        # Ledger recorded the aborted run.
        with open(os.path.join(d, "runs.log")) as f:
            assert "status=ABORTED" in f.read()


def _main():
    for name in ("test_fire_calls_aborts_after_threshold", "test_main_returns_abort_exit_code"):
        globals()[name]()
        print(f"PASS {name}")
    print("OK — 2 abort tests")


if __name__ == "__main__":
    _main()
