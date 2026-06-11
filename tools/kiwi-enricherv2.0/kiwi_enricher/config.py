"""config.py — load config.yaml and parse corridors.md (the coverage source of truth).

corridors.md is human-owned markdown; BOTH tier tables are machine-parsed here
(v2.0): Tier 1 = fan-out EU corridors (refreshed every run), Tier 2 = legacy
self-gated sweep corridors. Only rows whose first cell is a 3-letter uppercase
IATA are treated as corridors, so prose and separator rows are ignored safely.

v2.0 also parses + validates the `fanout` config section. The anchor must be a
YYYY-MM-DD date or the literal "SET-ON-GO-LIVE" placeholder; only --plan
tolerates the placeholder (compute_fanout_window hard-exits on it).
"""
import datetime
import os
import re

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # tools/kiwi-enricherv2.0/
DEFAULT_CONFIG = os.path.join(ROOT, "config.yaml")
DEFAULT_CORRIDORS = os.path.join(ROOT, "corridors.md")

_IATA_RE = re.compile(r"^[A-Z]{3}$")

ANCHOR_PLACEHOLDER = "SET-ON-GO-LIVE"


class Corridor:
    __slots__ = ("iata", "city", "region")

    def __init__(self, iata, city, region):
        self.iata = iata
        self.city = city
        self.region = region

    def __repr__(self):
        return f"Corridor({self.iata}, {self.city!r}, {self.region})"


class Config:
    def __init__(self, data, tier1, tier2):
        self._d = data
        self.tier1 = tier1
        self.tier2 = tier2
        self.corridors = list(tier1) + list(tier2)  # combined, for lookups

    # --- fan-out section (Tier 1) ---
    @property
    def _fanout(self):
        return self._d.get("fanout") or {}

    @property
    def fanout_anchor_raw(self):
        """The raw anchor value ("SET-ON-GO-LIVE" placeholder or YYYY-MM-DD)."""
        return self._fanout.get("anchor")

    @property
    def fanout_anchor(self):
        """datetime.date of the anchor, or None while still SET-ON-GO-LIVE."""
        raw = self.fanout_anchor_raw
        if raw is None or str(raw) == ANCHOR_PLACEHOLDER:
            return None
        if isinstance(raw, datetime.date):
            return raw  # yaml may parse an unquoted date natively
        return datetime.date.fromisoformat(str(raw))

    @property
    def fanout_cycle_len(self):
        return int(self._fanout.get("cycle_len", 20))

    @property
    def fanout_start_offset_days(self):
        return int(self._fanout.get("start_offset_days", 14))

    @property
    def fanout_window_width_days(self):
        return int(self._fanout.get("window_width_days", 7))

    @property
    def fanout_flex(self):
        return int(self._fanout.get("flex", 3))

    @property
    def fanout_origins_iata(self):
        return [str(o).upper() for o in self._fanout.get("origins_iata", [])]

    @property
    def fanout_ramp_days_8_origins(self):
        return int(self._fanout.get("ramp_days_8_origins", 2))

    @property
    def fanout_ttl_gate_days(self):
        return int(self._fanout.get("ttl_gate_days", 21))

    # --- plain config accessors (Tier 2 / shared) ---
    @property
    def origins(self):
        return list(self._d.get("origins", []))

    @property
    def origin_iatas(self):
        return dict(self._d.get("origin_iatas", {}))

    @property
    def origin_codes(self):
        return dict(self._d.get("origin_codes", {}))

    def origin_code(self, origin_city):
        return self.origin_codes.get(origin_city) or origin_city.lower().replace(" ", "_")

    def origin_iata_gate(self, origin_city):
        return list(self.origin_iatas.get(origin_city, []))

    @property
    def cadence_days(self):
        return int(self._d.get("cadence_days", 10))

    @property
    def target_offset_days(self):
        return int(self._d.get("target_offset_days", 56))

    @property
    def target_floor_days(self):
        return int(self._d.get("target_floor_days", 30))

    @property
    def window_half_days(self):
        return int(self._d.get("window_half_days", 7))

    @property
    def call_center_offsets(self):
        return list(self._d.get("call_center_offsets", [-5, 0, 5]))

    @property
    def flex(self):
        return int(self._d.get("flex", 3))

    @property
    def curr(self):
        return self._d.get("curr", "USD")

    @property
    def sort(self):
        return self._d.get("sort", "price")

    @property
    def concurrency(self):
        return max(1, int(self._d.get("concurrency", 1)))

    @property
    def jitter_seconds(self):
        j = self._d.get("jitter_seconds", [1.0, 2.0])
        return (float(j[0]), float(j[1]))

    @property
    def max_retries(self):
        return int(self._d.get("max_retries", 3))

    @property
    def timeout_seconds(self):
        return float(self._d.get("timeout_seconds", 30))

    @property
    def consecutive_failure_abort(self):
        return int(self._d.get("consecutive_failure_abort", 3))

    @property
    def trip_type(self):
        return self._d.get("trip_type", "one_way")

    @property
    def default_region(self):
        return self._d.get("default_region", "north_america")

    @property
    def dev_project_ref(self):
        return self._d.get("dev_project_ref", "cxqcdjbuxetwecztmkxe")

    def corridor(self, iata):
        iata = iata.upper()
        for c in self.corridors:
            if c.iata == iata:
                return c
        return None

    def is_tier1(self, iata):
        iata = iata.upper()
        return any(c.iata == iata for c in self.tier1)


def parse_corridors(path=DEFAULT_CORRIDORS):
    """Parse BOTH tier tables from corridors.md.

    Returns (tier1, tier2): lists of Corridor under the "## Tier 1" and
    "## Tier 2" headings respectively. Duplicate IATAs are deduped globally
    (first tier wins), so a corridor can never run in both tiers.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    tier1, tier2 = [], []
    seen = set()
    current = None  # None | tier1 | tier2
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("##"):
            # Section boundary: only consume rows under a tier heading.
            low = stripped.lower()
            if low.startswith("## tier 1"):
                current = tier1
            elif low.startswith("## tier 2"):
                current = tier2
            else:
                current = None
            continue
        if current is None or not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 3:
            continue
        iata = cells[0].upper()
        if not _IATA_RE.match(iata):
            continue  # header row, separator row, or prose
        if iata in seen:
            continue
        seen.add(iata)
        current.append(Corridor(iata, cells[1], cells[2] or "north_america"))
    return tier1, tier2


def _validate_fanout(data, config_path):
    """Fail fast on a malformed fanout section (anchor is the load-bearing knob)."""
    fan = data.get("fanout") or {}
    raw = fan.get("anchor")
    if raw is None:
        raise SystemExit(
            f"ERROR: config {config_path}: fanout.anchor is missing. Set it to the "
            f"YYYY-MM-DD of the first scheduled run (or '{ANCHOR_PLACEHOLDER}' "
            "pre-go-live, which only --plan tolerates)."
        )
    if not (isinstance(raw, datetime.date) or str(raw) == ANCHOR_PLACEHOLDER):
        try:
            datetime.date.fromisoformat(str(raw))
        except ValueError:
            raise SystemExit(
                f"ERROR: config {config_path}: fanout.anchor={raw!r} is neither a "
                f"YYYY-MM-DD date nor '{ANCHOR_PLACEHOLDER}'."
            ) from None
    if not fan.get("origins_iata"):
        raise SystemExit(f"ERROR: config {config_path}: fanout.origins_iata is empty.")


def load(config_path=DEFAULT_CONFIG, corridors_path=DEFAULT_CORRIDORS):
    with open(config_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    _validate_fanout(data, config_path)
    tier1, tier2 = parse_corridors(corridors_path)
    return Config(data, tier1, tier2)


if __name__ == "__main__":
    cfg = load()
    print(f"fanout: anchor={cfg.fanout_anchor_raw} cycle={cfg.fanout_cycle_len} "
          f"offset={cfg.fanout_start_offset_days} width={cfg.fanout_window_width_days} "
          f"origins={len(cfg.fanout_origins_iata)} ttl={cfg.fanout_ttl_gate_days}")
    print(f"legacy origins: {cfg.origins}")
    print(f"cadence_days={cfg.cadence_days} offset={cfg.target_offset_days} "
          f"window_half={cfg.window_half_days} centers={cfg.call_center_offsets}")
    print(f"tier1 ({len(cfg.tier1)}):")
    for c in cfg.tier1:
        print(f"  {c.iata} {c.city} ({c.region})")
    print(f"tier2 ({len(cfg.tier2)}):")
    for c in cfg.tier2:
        print(f"  {c.iata} {c.city} ({c.region})")
