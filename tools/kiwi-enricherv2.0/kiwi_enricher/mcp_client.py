#!/usr/bin/env python3
"""mcp_client.py — hardened, stdlib-only MCP client for mcp.kiwi.com.

Ports the proven JS spike client (PRD appendix, verified 2026-06-03) to Python
and hardens it for an unattended cron service against a free, unversioned,
v0.0.1 public server. No third-party deps — uses urllib so `--selftest` and live
Kiwi calls run with zero pip installs.

Protocol (streamable HTTP / JSON-RPC over POST https://mcp.kiwi.com):
  initialize  → capture Mcp-Session-Id response header (sent on every later call)
  notifications/initialized
  tools/list  → contract check (pin search-flight inputSchema hash; abort on drift)
  tools/call  → search-flight

Hardening over the spike:
  - 30s timeouts, 3 retries with exponential backoff + jitter on 429/5xx/network
  - Session re-init on 4xx session-expiry, then a single replay of the call
  - Schema contract check: sha256 of the pinned search-flight inputSchema
  - Handles both SSE (`data:` lines) and plain-JSON responses
  - Good-citizen jitter helper (1–2s) for the orchestrator to pace calls

CLI:
  python -m kiwi_enricher.mcp_client --selftest
      initialize + tools/list + contract check, then one live NYC→DUB call at
      T+56d; saves the itineraries to disk and prints only counts/sizes.
  python -m kiwi_enricher.mcp_client --print-contract
      print the live search-flight inputSchema hash (to pin in PINNED_SCHEMA_HASH).
"""
import argparse
import datetime
import hashlib
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request

DEFAULT_ENDPOINT = "https://mcp.kiwi.com"
# 2026-06-30: Kiwi migrated to the nested `search-flights-structured` tool
# (new input schema, new response shape; see process_kiwi.py for the remap).
# 2026-07-01: Kiwi renamed that same tool back to `search-flight` — identical
# schema (hash unchanged, still a20bab5f), only the registered name flipped.
SEARCH_FLIGHT_TOOL = "search-flight"
# Kiwi keeps relabeling this same flight-search tool. The contract gate anchors
# on the pinned inputSchema hash (the stable part) and treats the name as just a
# label, so a rename resolves automatically. These are the names seen so far; a
# brand-new one still resolves via the schema hash and is logged for adding here.
TOOL_NAME_ALIASES = {"search-flight", "search-flights-structured"}
CLIENT_NAME = "kiwi-enricher"
CLIENT_VERSION = "1.0.0"
PROTOCOL_VERSION = "2025-03-26"

# Pinned sha256 of the tool's inputSchema (canonical json, sort_keys).
# Re-pinned 2026-06-30 for search-flights-structured after a clean live selftest
# (server kiwicom-flight-search v1.15.0). On drift the run aborts before any calls
# — re-pin via `python -m kiwi_enricher.mcp_client --print-contract`.
PINNED_SCHEMA_HASH = "b903440688d9b00e21302f13300319318a05c036ed4ca8545f1a7f36d45b661f"

# Substrings that signal an expired/invalid session (→ re-initialize and replay).
_SESSION_ERROR_HINTS = ("session", "mcp-session-id", "session id", "no valid session")


class MCPError(Exception):
    """Transport or JSON-RPC level failure that survived all retries."""


class ContractError(Exception):
    """search-flight inputSchema drifted from the pinned hash (or tool missing)."""


def format_kiwi_date(d: datetime.date) -> str:
    """Kiwi's departureDate is dd/mm/yyyy — the documented date footgun."""
    return d.strftime("%d/%m/%Y")


class KiwiMCPClient:
    def __init__(
        self,
        endpoint: str = DEFAULT_ENDPOINT,
        timeout: float = 30.0,
        max_retries: int = 3,
        backoff_base: float = 1.0,
        backoff_cap: float = 30.0,
        jitter_range=(1.0, 2.0),
        logger=None,
    ):
        self.endpoint = endpoint
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_base = backoff_base
        self.backoff_cap = backoff_cap
        self.jitter_range = jitter_range
        self.session_id = None
        self.tool_name = SEARCH_FLIGHT_TOOL  # live name resolved by check_contract()
        self._id = 0
        self._log = logger or (lambda msg: print(f"[mcp] {msg}", file=sys.stderr))

    # --- low-level HTTP ----------------------------------------------------

    def _next_id(self) -> int:
        self._id += 1
        return self._id

    def _post(self, body: dict):
        """One HTTP attempt. Returns (status, headers, text). Raises on network."""
        data = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(self.endpoint, data=data, method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/json, text/event-stream")
        if self.session_id:
            req.add_header("Mcp-Session-Id", self.session_id)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                text = resp.read().decode("utf-8", "replace")
                return resp.status, resp.headers, text
        except urllib.error.HTTPError as e:
            # HTTP errors (4xx/5xx) carry a body + headers we still want to read.
            body_text = ""
            try:
                body_text = e.read().decode("utf-8", "replace")
            except Exception:
                pass
            return e.code, e.headers, body_text

    @staticmethod
    def _parse_response(headers, text):
        """Extract the JSON-RPC message from an SSE or plain-JSON response.

        SSE: take the last `data:` line that parses to a JSON-RPC message.
        """
        ctype = ""
        try:
            ctype = (headers.get("Content-Type") or "").lower()
        except Exception:
            pass

        def looks_rpc(j):
            return isinstance(j, dict) and ("result" in j or "error" in j or "id" in j)

        if "text/event-stream" in ctype:
            found = None
            for line in text.split("\n"):
                line = line.strip()
                if not line.startswith("data:"):
                    continue
                try:
                    j = json.loads(line[5:].strip())
                except json.JSONDecodeError:
                    continue
                if looks_rpc(j):
                    found = j
            return found

        # Plain JSON (or untyped). Try whole body, then fall back to SSE scan.
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            for line in text.split("\n"):
                line = line.strip()
                if line.startswith("data:"):
                    try:
                        j = json.loads(line[5:].strip())
                        if looks_rpc(j):
                            return j
                    except json.JSONDecodeError:
                        continue
            return None

    def _backoff(self, attempt, reason, retry_after=None):
        if retry_after:
            try:
                delay = min(float(retry_after), self.backoff_cap)
            except (TypeError, ValueError):
                delay = min(self.backoff_base * (2 ** (attempt - 1)), self.backoff_cap)
        else:
            delay = min(self.backoff_base * (2 ** (attempt - 1)), self.backoff_cap)
        delay += random.uniform(0, 1.0)  # decorrelate retries
        self._log(f"{reason}; backoff {delay:.1f}s (attempt {attempt}/{self.max_retries})")
        time.sleep(delay)

    @staticmethod
    def _looks_like_session_error(text):
        low = (text or "").lower()
        return any(h in low for h in _SESSION_ERROR_HINTS)

    def _rpc(self, method, params=None, is_notification=False, _allow_reinit=True):
        """Send a JSON-RPC request/notification with retries + session recovery."""
        body = {"jsonrpc": "2.0", "method": method}
        if not is_notification:
            body["id"] = self._next_id()
        if params is not None:
            body["params"] = params

        attempt = 0
        while True:
            attempt += 1
            try:
                status, headers, text = self._post(body)
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                if attempt > self.max_retries:
                    raise MCPError(f"{method}: network error after {self.max_retries} retries: {e}")
                self._backoff(attempt, f"{method}: network error ({e})")
                continue

            sid = None
            try:
                sid = headers.get("Mcp-Session-Id") or headers.get("mcp-session-id")
            except Exception:
                pass
            if sid:
                self.session_id = sid

            if 200 <= status < 300:
                if is_notification:
                    return None
                msg = self._parse_response(headers, text)
                if msg is None:
                    if attempt > self.max_retries:
                        raise MCPError(f"{method}: unparseable response after retries: {text[:200]!r}")
                    self._backoff(attempt, f"{method}: unparseable response")
                    continue
                if isinstance(msg, dict) and msg.get("error"):
                    raise MCPError(f"{method}: JSON-RPC error {msg['error']}")
                return msg.get("result") if isinstance(msg, dict) else msg

            # Session expired/invalid → re-init once, then replay the call once.
            if (
                status in (400, 401, 403, 404)
                and _allow_reinit
                and method != "initialize"
                and self._looks_like_session_error(text)
            ):
                self._log(f"{method}: HTTP {status} session error; re-initializing")
                self.session_id = None
                self.initialize()
                self.initialized()
                return self._rpc(method, params, is_notification, _allow_reinit=False)

            # Rate-limit / transient server error → backoff + retry.
            if status == 429 or 500 <= status < 600:
                if attempt > self.max_retries:
                    raise MCPError(f"{method}: HTTP {status} after {self.max_retries} retries: {text[:200]!r}")
                retry_after = None
                try:
                    retry_after = headers.get("Retry-After")
                except Exception:
                    pass
                self._backoff(attempt, f"{method}: HTTP {status}", retry_after=retry_after)
                continue

            # Anything else is non-retryable.
            raise MCPError(f"{method}: HTTP {status}: {text[:300]!r}")

    # --- lifecycle ---------------------------------------------------------

    def initialize(self):
        result = self._rpc(
            "initialize",
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": CLIENT_NAME, "version": CLIENT_VERSION},
            },
        )
        return result or {}

    def initialized(self):
        self._rpc("notifications/initialized", is_notification=True)

    def tools_list(self):
        result = self._rpc("tools/list") or {}
        return result.get("tools", [])

    def call_tool(self, name, arguments):
        return self._rpc("tools/call", {"name": name, "arguments": arguments})

    # --- contract check ----------------------------------------------------

    @staticmethod
    def schema_hash(schema) -> str:
        canon = json.dumps(schema or {}, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canon.encode("utf-8")).hexdigest()

    def check_contract(self, tools, pinned=PINNED_SCHEMA_HASH):
        """Resolve the flight-search tool and gate on its interface.

        Anchors on the pinned inputSchema hash (the stable part) rather than the
        tool's name, so a Kiwi rename resolves automatically as long as the tool
        actually does the same thing. Falls back to known name aliases when there
        is no pin (e.g. --print-contract). Sets self.tool_name to the live name so
        tools/call uses the right label.

        Returns (hash, ok): ok is True/False, or None if not yet pinned.
        Raises ContractError if the tool's inputs genuinely changed or it's gone.
        """
        have_pin = bool(pinned) and pinned != "__UNPINNED__"
        tool = None
        matched_by = None

        # Primary: match by the pinned schema fingerprint — survives renames.
        if have_pin:
            candidates = [t for t in tools if self.schema_hash(t.get("inputSchema")) == pinned]
            if len(candidates) > 1:
                raise ContractError(
                    f"ambiguous schema match: {len(candidates)} tools share pinned "
                    f"hash {pinned} (saw: {[t.get('name') for t in tools]})"
                )
            if candidates:
                tool, matched_by = candidates[0], "schema"

        # Fallback: match by a known name alias (covers the unpinned path).
        if tool is None:
            tool = next((t for t in tools if t.get("name") in TOOL_NAME_ALIASES), None)
            if tool is not None:
                matched_by = "name"

        if tool is None:
            raise ContractError(
                f"flight-search tool not found — nothing matched pinned schema "
                f"{pinned} or known names {sorted(TOOL_NAME_ALIASES)} "
                f"(saw: {[t.get('name') for t in tools]}). "
                "Kiwi changed the tool's inputs — human review before running."
            )

        self.tool_name = tool.get("name")
        h = self.schema_hash(tool.get("inputSchema"))
        if not have_pin:
            return h, None
        if h != pinned:
            # Only reachable via the name-alias fallback; the schema branch guarantees a match.
            raise ContractError(
                f"{self.tool_name} inputSchema drift: got {h}, pinned {pinned}. "
                "Schema changed — human review before running."
            )
        if matched_by == "schema" and self.tool_name not in TOOL_NAME_ALIASES:
            self._log(
                f"tool renamed to '{self.tool_name}' (matched by pinned schema hash) "
                f"— proceeding; consider adding it to TOOL_NAME_ALIASES."
            )
        return h, True

    def connect_and_verify(self, pinned=PINNED_SCHEMA_HASH):
        """Full handshake + contract gate. Returns (server_info, tools, hash)."""
        info = self.initialize()
        self.initialized()
        tools = self.tools_list()
        h, ok = self.check_contract(tools, pinned=pinned)
        return info, tools, h

    # --- search-flight -----------------------------------------------------

    def search_flight(self, fly_from, fly_to, departure_date, flex=3, curr="USD", sort="price"):
        """departure_date: a datetime.date OR an already-formatted dd/mm/yyyy str."""
        if isinstance(departure_date, datetime.date):
            departure_date = format_kiwi_date(departure_date)
        # search-flights-structured schema (2026-06-30): departureDateFlexDays
        # replaces departureDateFlexRange, currency replaces curr, sort is gone.
        args = {
            "flyFrom": fly_from,
            "flyTo": fly_to,
            "departureDate": departure_date,
            "departureDateFlexDays": flex,
            "currency": curr,
        }
        return self.call_tool(self.tool_name, args)

    @staticmethod
    def _is_tool_error(result, text):
        """A 200 can still carry a tool-level failure (the server returns
        `fetch failed` / an error content block on upstream backend hiccups).
        Treat those as retryable failures, not valid payloads."""
        if isinstance(result, dict) and result.get("isError"):
            return True
        t = (text or "").strip()
        if not t:
            return True
        low = t.lower()
        if low.startswith("fetch failed") or low.startswith("mcp error") or low == "error":
            return True
        # A real payload is JSON (array of itineraries, possibly with preamble).
        if "[" not in t and "{" not in t:
            return True
        return False

    def search_flight_text(self, fly_from, fly_to, departure_date, flex=3, curr="USD",
                           sort="price", max_tries=None):
        """search-flight with tool-level error detection + retry (runbook retry rule).

        Returns the validated raw payload text. Raises MCPError if every attempt
        returns a tool-level error (e.g. persistent `fetch failed`).
        """
        tries = max_tries or self.max_retries
        last = None
        for attempt in range(1, tries + 1):
            try:
                result = self.search_flight(fly_from, fly_to, departure_date, flex, curr, sort)
                text = self.extract_text_payload(result)
            except MCPError as e:
                last = str(e)
                if attempt >= tries:
                    raise
                self._backoff(attempt, f"search-flight transport error: {last}")
                continue
            if self._is_tool_error(result, text):
                last = (text or "").strip()[:120]
                if attempt >= tries:
                    raise MCPError(f"search-flight tool error after {tries} tries: {last!r}")
                self._backoff(attempt, f"search-flight tool error: {last!r}")
                continue
            return text
        raise MCPError(f"search-flight failed after {tries} tries: {last!r}")

    @staticmethod
    def extract_text_payload(tool_result) -> str:
        """Pull the raw text content block out of a tools/call result.

        This is exactly the text process_kiwi.py expects to parse: a JSON array
        of itineraries (possibly with preamble). We DO NOT parse/inspect it here
        beyond extraction — keep payloads off the orchestrator's hot path.
        """
        if not isinstance(tool_result, dict):
            raise MCPError(f"unexpected tools/call result type: {type(tool_result)}")
        content = tool_result.get("content")
        if isinstance(content, list):
            texts = [b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"]
            if texts:
                return "\n".join(texts)
        # Defensive fallbacks for wrapper shape changes.
        if isinstance(tool_result.get("text"), str):
            return tool_result["text"]
        return json.dumps(tool_result)

    def jitter_sleep(self):
        """Good-citizen pause between calls (1–2s default)."""
        time.sleep(random.uniform(*self.jitter_range))


# --- CLI -------------------------------------------------------------------

def _count_itineraries(text):
    """Best-effort itinerary count from a raw payload (for self-test reporting)."""
    try:
        start = min(i for i in (text.find("{"), text.find("[")) if i >= 0)
        obj, _ = json.JSONDecoder().raw_decode(text[start:])
    except (ValueError, json.JSONDecodeError):
        return None
    if isinstance(obj, list):
        return len(obj)
    if isinstance(obj, dict):
        for k in ("data", "itineraries", "results"):
            if isinstance(obj.get(k), list):
                return len(obj[k])
    return None


def _selftest(args):
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = args.out_dir or os.path.join(os.path.dirname(here), "results", "selftest")
    os.makedirs(out_dir, exist_ok=True)

    client = KiwiMCPClient(endpoint=args.endpoint, timeout=args.timeout)

    print("[1/4] initialize ...")
    info = client.initialize()
    client.initialized()
    server = info.get("serverInfo", {}) if isinstance(info, dict) else {}
    print(f"      session={client.session_id} server={server.get('name')} v{server.get('version')}")

    print("[2/4] tools/list ...")
    tools = client.tools_list()
    print(f"      tools: {[t.get('name') for t in tools]}")

    print("[3/4] contract check ...")
    h, ok = client.check_contract(tools)
    if ok is None:
        print(f"      search-flight inputSchema hash = {h}")
        print(f"      NOT PINNED yet — set PINNED_SCHEMA_HASH = \"{h}\" to enable the gate.")
    elif ok:
        print(f"      OK — search-flight inputSchema matches pinned hash {h}")

    if args.skip_live:
        print("[4/4] live call SKIPPED (--skip-live)")
        return 0

    target = datetime.date.today() + datetime.timedelta(days=56)
    dep = format_kiwi_date(target)
    print(f"[4/4] live call New York→DUB departureDate={dep} (T+56d) flex=3 ...")
    t0 = time.time()
    result = client.search_flight("New York", "DUB", target, flex=3, curr="USD", sort="price")
    elapsed = time.time() - t0
    text = client.extract_text_payload(result)
    n = _count_itineraries(text)
    path = os.path.join(out_dir, "selftest_nyc_dub.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    size = os.path.getsize(path)
    print(f"      itineraries={n}  bytes={size}  elapsed={elapsed:.1f}s  saved={path}")
    if not n or n <= 0:
        print("      FAIL: live call returned 0 itineraries", file=sys.stderr)
        return 1
    print("SELFTEST OK")
    return 0


def _print_contract(args):
    client = KiwiMCPClient(endpoint=args.endpoint, timeout=args.timeout)
    client.initialize()
    client.initialized()
    tools = client.tools_list()
    h, _ = client.check_contract(tools, pinned=None)
    print(h)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Hardened MCP client for mcp.kiwi.com")
    ap.add_argument("--endpoint", default=DEFAULT_ENDPOINT)
    ap.add_argument("--timeout", type=float, default=30.0)
    ap.add_argument("--out-dir", default=None, help="where the self-test saves the live payload")
    ap.add_argument("--selftest", action="store_true", help="initialize + tools/list + contract + 1 live call")
    ap.add_argument("--skip-live", action="store_true", help="self-test without the live Kiwi call")
    ap.add_argument("--print-contract", action="store_true", help="print live search-flight inputSchema hash")
    args = ap.parse_args(argv)

    try:
        if args.print_contract:
            return _print_contract(args)
        if args.selftest:
            return _selftest(args)
        ap.print_help()
        return 0
    except (MCPError, ContractError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
