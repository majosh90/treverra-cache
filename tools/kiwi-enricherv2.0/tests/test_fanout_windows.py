#!/usr/bin/env python3
"""Fan-out window math unit tests (v2.0 Tier 1).

Simulates 40 consecutive daily runs from a fixed anchor and asserts the
20-day cycle tiles exactly 140 departure days with no gaps/overlaps, the
booking horizon never dips under T+14, and the origin ramp behaves.
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kiwi_enricher.orchestrate import ramp_origins  # noqa: E402
from kiwi_enricher.windows import compute_fanout_window, fanout_cycle_day  # noqa: E402

ANCHOR = datetime.date(2026, 7, 1)
ORIGINS_15 = ["JFK", "LAX", "ORD", "EWR", "BOS", "MIA", "SFO", "ATL",
              "LGA", "DFW", "MDW", "DEN", "SEA", "IAD", "YUL"]


def _window(day):
    today = ANCHOR + datetime.timedelta(days=day)
    return compute_fanout_window(today, ANCHOR.isoformat())


def test_cycle1_tiles_140_days_no_gaps_no_overlaps():
    covered = []
    for day in range(20):  # cycle 1: k = 0..19
        w = _window(day)
        assert fanout_cycle_day(w.today, ANCHOR) == day
        days = [w.window_start + datetime.timedelta(days=i)
                for i in range((w.window_end - w.window_start).days + 1)]
        assert len(days) == 7
        covered.extend(days)
    unique = set(covered)
    assert len(covered) == 140, f"expected 140 window-days, got {len(covered)}"
    assert len(unique) == 140, "overlap detected (duplicate covered days)"
    span_lo, span_hi = min(unique), max(unique)
    assert span_lo == ANCHOR + datetime.timedelta(days=14)
    assert span_hi == ANCHOR + datetime.timedelta(days=153)
    # 0 gaps: the span [anchor+14, anchor+153] is exactly 140 days, all covered.
    assert (span_hi - span_lo).days + 1 == 140


def test_cycle2_day20_restarts_at_anchor_plus_34():
    w = _window(20)  # cycle 2, k=0
    assert fanout_cycle_day(w.today, ANCHOR) == 0
    assert w.window_start == ANCHOR + datetime.timedelta(days=34)
    assert w.window_end == ANCHOR + datetime.timedelta(days=40)


def test_booking_horizon_never_under_14_days():
    for day in range(40):
        w = _window(day)
        lead = (w.window_start - w.today).days
        assert lead >= 14, f"day {day}: window_start only {lead}d out"


def test_single_center_is_window_midpoint():
    for day in (0, 7, 19, 23, 39):
        w = _window(day)
        assert len(w.centers) == 1
        assert w.centers[0] == w.window_start + datetime.timedelta(days=3)


def test_equivalent_today_form():
    # window_start = cycle_start + 14 + 7k  ≡  today + 14 + 6k
    for day in range(40):
        w = _window(day)
        k = fanout_cycle_day(w.today, ANCHOR)
        assert w.window_start == w.today + datetime.timedelta(days=14 + 6 * k)


def test_ramp_selects_8_then_15_origins():
    assert ramp_origins(ORIGINS_15, 0, 2) == ORIGINS_15[:8]
    assert ramp_origins(ORIGINS_15, 1, 2) == ORIGINS_15[:8]
    assert ramp_origins(ORIGINS_15, 2, 2) == ORIGINS_15
    assert ramp_origins(ORIGINS_15, 39, 2) == ORIGINS_15


def test_anchor_guard_hard_exits():
    today = datetime.date(2026, 6, 11)
    for bad in (None, "", "SET-ON-GO-LIVE", "not-a-date"):
        try:
            compute_fanout_window(today, bad)
            assert False, f"expected SystemExit for anchor={bad!r}"
        except SystemExit as e:
            assert "fanout.anchor" in str(e)
    try:
        compute_fanout_window(today, "2026-07-01")  # future anchor
        assert False, "expected SystemExit for future anchor"
    except SystemExit as e:
        assert "future" in str(e)


def _main():
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"OK — {len(fns)} fan-out window tests")


if __name__ == "__main__":
    _main()
