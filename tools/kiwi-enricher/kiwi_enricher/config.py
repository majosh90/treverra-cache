"""config.py — load config.yaml and parse corridors.md (the coverage source of truth).

corridors.md is human-owned markdown; the Tier-1 table is machine-parsed here.
Only rows whose first cell is a 3-letter uppercase IATA are treated as corridors,
so prose and the Tier-2 section are ignored safely.
"""
import os
import re

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # tools/kiwi-enricher/
DEFAULT_CONFIG = os.path.join(ROOT, "config.yaml")
DEFAULT_CORRIDORS = os.path.join(ROOT, "corridors.md")

_IATA_RE = re.compile(r"^[A-Z]{3}$")


class Corridor:
    __slots__ = ("iata", "city", "region")

    def __init__(self, iata, city, region):
        self.iata = iata
        self.city = city
        self.region = region

    def __repr__(self):
        return f"Corridor({self.iata}, {self.city!r}, {self.region})"


class Config:
    def __init__(self, data, corridors):
        self._d = data
        self.corridors = corridors

    # --- plain config accessors ---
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
        return max(1, int(self._d.get("concurrency", 2)))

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


def parse_corridors(path=DEFAULT_CORRIDORS):
    """Parse the Tier-1 table from corridors.md into a list of Corridor."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    corridors = []
    seen = set()
    in_tier1 = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("##"):
            # Section boundary: only consume rows under the Tier-1 heading.
            in_tier1 = stripped.lower().startswith("## tier 1")
            continue
        if not in_tier1 or not stripped.startswith("|"):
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
        corridors.append(Corridor(iata, cells[1], cells[2] or "north_america"))
    return corridors


def load(config_path=DEFAULT_CONFIG, corridors_path=DEFAULT_CORRIDORS):
    with open(config_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    corridors = parse_corridors(corridors_path)
    return Config(data, corridors)


if __name__ == "__main__":
    cfg = load()
    print(f"origins: {cfg.origins}")
    print(f"cadence_days={cfg.cadence_days} offset={cfg.target_offset_days} "
          f"window_half={cfg.window_half_days} centers={cfg.call_center_offsets}")
    print(f"{len(cfg.corridors)} corridors:")
    for c in cfg.corridors:
        print(f"  {c.iata} {c.city} ({c.region})")
