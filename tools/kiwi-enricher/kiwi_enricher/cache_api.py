"""cache_api.py — read search_cache freshness via Supabase PostgREST (stdlib only).

The staleness self-gate only needs to READ the newest cache row per corridor — a
plain PostgREST GET with the documented service-role key. This deliberately avoids
needing a direct-Postgres DSN just to plan (the psycopg2 DSN is only required for
the WRITE path in upsert.py / M3).

HARD RULE (per Josh, M2): freshness counts ONLY region_filter='north_america' rows.
NULL-region rows never count toward a corridor's freshness — so e.g. OPO (which has
only NULL-region rows) gates as MISSING. We enforce this with `region_filter=eq.north_america`
in the query, so NULL rows are physically excluded from the result.
"""
import datetime
import json
import os
import urllib.parse
import urllib.request


def _env(name, env=None):
    return (env or os.environ).get(name)


def load_dotenv(path):
    """Minimal .env loader (KEY=VALUE lines). Does not overwrite real env vars."""
    out = {}
    if not path or not os.path.isfile(path):
        return out
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def _parse_ts(s):
    """Parse a PostgREST timestamptz into an aware datetime."""
    if not s:
        return None
    s = s.replace("Z", "+00:00")
    try:
        return datetime.datetime.fromisoformat(s)
    except ValueError:
        # Trim sub-second precision longer than 6 digits, if any.
        if "." in s:
            head, rest = s.split(".", 1)
            frac = "".join(ch for ch in rest if ch.isdigit())[:6]
            tz = rest[len(frac):] if not rest[:1].isdigit() else ""
            # Recover the tz suffix from the original.
            for marker in ("+", "-"):
                idx = s.rfind(marker)
                if idx > 10:
                    tz = s[idx:]
                    break
            try:
                return datetime.datetime.fromisoformat(f"{head}.{frac}{tz}")
            except ValueError:
                return None
        return None


def newest_na_updated_at(base_url, service_key, timeout=30):
    """Return {destination_iata: aware datetime} of the newest north_america row.

    Only region_filter='north_america' rows are considered (NULL rows excluded).
    """
    base_url = base_url.rstrip("/")
    params = {
        "select": "destination_iata,updated_at",
        "region_filter": "eq.north_america",
        "order": "updated_at.desc",
    }
    url = f"{base_url}/rest/v1/search_cache?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, method="GET")
    req.add_header("apikey", service_key)
    req.add_header("Authorization", f"Bearer {service_key}")
    req.add_header("Accept", "application/json")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        rows = json.loads(resp.read().decode("utf-8", "replace"))

    newest = {}
    for r in rows:
        iata = (r.get("destination_iata") or "").upper()
        ts = _parse_ts(r.get("updated_at"))
        if not iata or ts is None:
            continue
        if iata not in newest or ts > newest[iata]:
            newest[iata] = ts
    return newest


def fetch_rows(base_url, service_key, destination_iata, region_filter="north_america", timeout=30):
    """Fetch full cache rows (incl. the results array) for one destination+region.

    Used by the parity diff helper. region_filter=None fetches the NULL→'all' rows.
    """
    base_url = base_url.rstrip("/")
    params = {
        "select": "cache_key,destination_iata,region_filter,date_window_bucket,"
                  "window_start,window_end,trip_type,updated_at,results",
        "destination_iata": f"eq.{destination_iata.upper()}",
        "order": "updated_at.desc",
    }
    params["region_filter"] = "is.null" if region_filter is None else f"eq.{region_filter}"
    url = f"{base_url}/rest/v1/search_cache?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, method="GET")
    req.add_header("apikey", service_key)
    req.add_header("Authorization", f"Bearer {service_key}")
    req.add_header("Accept", "application/json")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))
