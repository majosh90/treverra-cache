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
