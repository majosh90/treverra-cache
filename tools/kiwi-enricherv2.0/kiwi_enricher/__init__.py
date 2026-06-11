"""kiwi-enricher — deterministic, zero-token refresh of Treverra's search_cache.

Replaces the kiwi-cache-enricher Cowork skill's in-context Kiwi calls with a
plain-HTTP MCP client + the skill's own process_kiwi.py (reused verbatim for the
filter/normalize/merge-SQL parity contract) + a psycopg upsert, wired to a daily
self-gated GitHub Actions cron.

HARD GUARD: writes target treverra-dev (cxqcdjbuxetwecztmkxe) only. Never prod.
"""

__version__ = "1.0.0"
