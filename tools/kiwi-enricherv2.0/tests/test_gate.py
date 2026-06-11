#!/usr/bin/env python3
"""Staleness self-gate unit tests, incl. the NULL-region / missing-row rule."""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kiwi_enricher import gate  # noqa: E402

NOW = datetime.datetime(2026, 6, 4, tzinfo=datetime.timezone.utc)


def _ago(days):
    return NOW - datetime.timedelta(days=days)


def test_missing_refreshes():
    # No NA row (e.g. OPO, which only has NULL-region rows) → REFRESH/missing.
    d = gate.decide("OPO", None, NOW, cadence_days=10)
    assert d.should_refresh and "missing" in d.reason and d.age_days is None


def test_stale_refreshes():
    d = gate.decide("AMS", _ago(12.6), NOW, cadence_days=10)
    assert d.should_refresh and "stale" in d.reason
    assert 12.5 < d.age_days < 12.7


def test_fresh_skips():
    d = gate.decide("DUB", _ago(2), NOW, cadence_days=10)
    assert not d.should_refresh and "fresh" in d.reason


def test_boundary_is_inclusive():
    # Exactly at cadence → stale (>=).
    assert gate.decide("X", _ago(10), NOW, cadence_days=10).should_refresh
    assert not gate.decide("X", _ago(9.999), NOW, cadence_days=10).should_refresh


def test_plan_counts():
    class C:
        def __init__(self, iata):
            self.iata = iata
    corridors = [C("OPO"), C("AMS"), C("DUB")]
    fresh = {"AMS": _ago(20), "DUB": _ago(1)}  # OPO missing, AMS stale, DUB fresh
    decisions = gate.plan(corridors, fresh, NOW, cadence_days=10)
    refresh = [d.iata for d in decisions if d.should_refresh]
    assert refresh == ["OPO", "AMS"]


def _main():
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"OK — {len(fns)} gate tests")


if __name__ == "__main__":
    _main()
