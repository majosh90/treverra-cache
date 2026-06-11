"""windows.py — window math, matching the skill runbook §Step 2 exactly.

T = today + target_offset_days (56), with a hard floor of today + target_floor_days
(30). window = [T - window_half_days, T + window_half_days] → a 15-day cache row.
Call centers = T + each call_center_offset (default T-5, T, T+5). flex ±3 then makes
the three calls' coverage union to T-8..T+8, which clips cleanly onto the T±7 window.

The cache row's date_window_bucket is `range_<window_start>_<window_end>` (the parity
contract with process_kiwi.emit_upsert_sql).
"""
import datetime


def format_kiwi_date(d: datetime.date) -> str:
    """Kiwi's departureDate is dd/mm/yyyy — the documented date footgun."""
    return d.strftime("%d/%m/%Y")


class Window:
    __slots__ = ("today", "target", "window_start", "window_end", "centers")

    def __init__(self, today, target, window_start, window_end, centers):
        self.today = today
        self.target = target
        self.window_start = window_start
        self.window_end = window_end
        self.centers = centers  # list[datetime.date], in offset order

    @property
    def window_start_iso(self):
        return self.window_start.isoformat()

    @property
    def window_end_iso(self):
        return self.window_end.isoformat()

    @property
    def bucket(self):
        return f"range_{self.window_start_iso}_{self.window_end_iso}"

    @property
    def date_count(self):
        return (self.window_end - self.window_start).days + 1

    def centers_kiwi(self):
        """dd/mm/yyyy strings for each call center, in order."""
        return [format_kiwi_date(c) for c in self.centers]

    def __repr__(self):
        return (f"Window(T={self.target.isoformat()}, "
                f"window=[{self.window_start_iso}..{self.window_end_iso}], "
                f"centers={[c.isoformat() for c in self.centers]})")


def compute_window(cfg, today=None):
    """Build the Window for a run. `today` defaults to date.today()."""
    if today is None:
        today = datetime.date.today()

    target = today + datetime.timedelta(days=cfg.target_offset_days)
    floor = today + datetime.timedelta(days=cfg.target_floor_days)
    if target < floor:  # 56 >= 30 always, but honor the guard
        target = floor

    half = datetime.timedelta(days=cfg.window_half_days)
    window_start = target - half
    window_end = target + half
    centers = [target + datetime.timedelta(days=off) for off in cfg.call_center_offsets]
    return Window(today, target, window_start, window_end, centers)


if __name__ == "__main__":
    from . import config
    w = compute_window(config.load())
    print(w)
    print(f"bucket={w.bucket}  date_count={w.date_count}")
    print(f"centers (dd/mm/yyyy)={w.centers_kiwi()}")
# --- v2.0 fan-out window math (Tier 1) --------------------------------------

def fanout_cycle_day(today: datetime.date, anchor: datetime.date, cycle_len: int = 20) -> int:
    """k = day index within the current refresh cycle: (today - anchor) % cycle_len."""
    return (today - anchor).days % cycle_len


def compute_fanout_window(today, anchor_iso, start_offset=14, window_width=7, cycle_len=20):
    """Build the anchor-indexed fan-out Window for `today` (Tier 1).

    k            = (today - anchor).days % cycle_len
    cycle_start  = today - k days                  (day-0 of the current cycle)
    window_start = cycle_start + (start_offset + 7*k) days
                 ≡ today + start_offset + 6*k days  — the cycle_start form makes
                   the tiling explicit: within one cycle, consecutive k windows
                   are contiguous 7-day blocks (no gaps, no overlaps), covering
                   [cycle_start+14, cycle_start+153] = 140 days over cycle_len=20.
    window_end   = window_start + 6 days           (7-day cache row)
    centers      = [window_start + 3 days]         (SINGLE call center; flex ±3
                                                    spans the whole window)

    `anchor_iso` is the YYYY-MM-DD of the first scheduled run (cycle day 0).
    Hard guard: a missing/placeholder anchor, or an anchor in the future,
    raises SystemExit — the operator must set fanout.anchor in config.yaml.
    """
    if isinstance(anchor_iso, datetime.date):
        anchor = anchor_iso
    else:
        try:
            anchor = datetime.date.fromisoformat(str(anchor_iso)) if anchor_iso else None
        except ValueError:
            anchor = None
    if anchor is None:
        raise SystemExit(
            "ERROR: fanout.anchor is not set (still SET-ON-GO-LIVE or invalid). "
            "Edit fanout.anchor in config.yaml to the YYYY-MM-DD of the first "
            "scheduled run before any live fan-out run."
        )
    if anchor > today:
        raise SystemExit(
            f"ERROR: fanout.anchor ({anchor.isoformat()}) is in the future "
            f"(today={today.isoformat()}). Set fanout.anchor in config.yaml to the "
            "date of the first scheduled run (cycle day 0), not a future date."
        )

    k = fanout_cycle_day(today, anchor, cycle_len)
    cycle_start = today - datetime.timedelta(days=k)
    window_start = cycle_start + datetime.timedelta(days=start_offset + 7 * k)
    window_end = window_start + datetime.timedelta(days=window_width - 1)
    centers = [window_start + datetime.timedelta(days=window_width // 2)]
    return Window(today, centers[0], window_start, window_end, centers)
