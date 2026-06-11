"""gate.py — staleness self-gate.

For each corridor, look at the newest region_filter='north_america' cache row:
  - no NA row            → REFRESH (reason: missing)
  - NA row age >= cadence → REFRESH (reason: stale)
  - else                  → SKIP    (reason: fresh)

NULL-region rows never count toward freshness (enforced upstream in cache_api by
`region_filter=eq.north_america`). This is why OPO — which has only NULL-region
rows — gates as MISSING and gets enriched.

The decision logic (`decide`) is pure and unit-tested; freshness is sourced either
live (PostgREST via cache_api) or from a JSON snapshot (for offline planning/tests).
"""
import datetime
import json

REFRESH = "REFRESH"
SKIP = "SKIP"


class Decision:
    __slots__ = ("iata", "action", "reason", "age_days")

    def __init__(self, iata, action, reason, age_days):
        self.iata = iata
        self.action = action
        self.reason = reason
        self.age_days = age_days

    @property
    def should_refresh(self):
        return self.action == REFRESH

    def __repr__(self):
        age = "    -" if self.age_days is None else f"{self.age_days:5.1f}"
        return f"{self.iata:<4} {self.action:<8} age={age}d  {self.reason}"


def decide(iata, newest_na, now, cadence_days):
    """Pure decision for one corridor.

    newest_na: aware datetime of the newest NA row, or None if there is none.
    """
    if newest_na is None:
        return Decision(iata, REFRESH, "missing: no north_america cache row", None)
    age_days = (now - newest_na).total_seconds() / 86400.0
    if age_days >= cadence_days:
        return Decision(iata, REFRESH, f"stale: NA row {age_days:.1f}d >= cadence {cadence_days}d", age_days)
    return Decision(iata, SKIP, f"fresh: NA row {age_days:.1f}d < cadence {cadence_days}d", age_days)


def plan(corridors, freshness, now, cadence_days):
    """Return a list[Decision] for the given corridors."""
    out = []
    for c in corridors:
        out.append(decide(c.iata, freshness.get(c.iata), now, cadence_days))
    return out


def load_snapshot(path):
    """Load {IATA: iso8601} freshness map from a JSON snapshot (offline planning)."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    out = {}
    for k, v in raw.items():
        if v is None:
            continue
        s = str(v).replace("Z", "+00:00")
        out[k.upper()] = datetime.datetime.fromisoformat(s)
    return out


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc)
