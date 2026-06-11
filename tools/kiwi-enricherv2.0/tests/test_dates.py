#!/usr/bin/env python3
"""Date-format + window-math unit tests (the dd/mm/yyyy footgun + T/window math)."""
import datetime
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kiwi_enricher import config  # noqa: E402
from kiwi_enricher.windows import compute_window, format_kiwi_date  # noqa: E402


def test_kiwi_date_is_ddmmyyyy():
    assert format_kiwi_date(datetime.date(2026, 7, 30)) == "30/07/2026"
    assert format_kiwi_date(datetime.date(2026, 1, 5)) == "05/01/2026"  # zero-padded


def test_window_math_fixed_today():
    cfg = config.load()
    w = compute_window(cfg, today=datetime.date(2026, 6, 4))
    assert w.target == datetime.date(2026, 7, 30)              # today + 56
    assert w.window_start == datetime.date(2026, 7, 23)        # T - 7
    assert w.window_end == datetime.date(2026, 8, 6)           # T + 7
    assert w.date_count == 15
    assert w.bucket == "range_2026-07-23_2026-08-06"
    assert [c.isoformat() for c in w.centers] == ["2026-07-25", "2026-07-30", "2026-08-04"]
    assert w.centers_kiwi() == ["25/07/2026", "30/07/2026", "04/08/2026"]


def test_30day_floor():
    # offset below the floor → T snaps to today + floor.
    cfg = SimpleNamespace(target_offset_days=10, target_floor_days=30,
                          window_half_days=7, call_center_offsets=[-5, 0, 5])
    w = compute_window(cfg, today=datetime.date(2026, 6, 4))
    assert w.target == datetime.date(2026, 7, 4)  # today + 30 (floor), not +10


def _main():
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"OK — {len(fns)} date/window tests")


if __name__ == "__main__":
    _main()
