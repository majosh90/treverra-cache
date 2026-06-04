#!/usr/bin/env python3
"""Schema-contract unit tests (hash stability + drift detection). No network."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kiwi_enricher.mcp_client import KiwiMCPClient, ContractError  # noqa: E402

SCHEMA = {"type": "object", "required": ["flyFrom", "flyTo", "departureDate"],
          "properties": {"flyFrom": {"type": "string"}, "flyTo": {"type": "string"}}}


def test_hash_is_key_order_independent():
    a = KiwiMCPClient.schema_hash({"b": 1, "a": 2})
    b = KiwiMCPClient.schema_hash({"a": 2, "b": 1})
    assert a == b
    assert a != KiwiMCPClient.schema_hash({"a": 2, "b": 3})


def test_check_contract_paths():
    c = KiwiMCPClient()  # __init__ does no network
    tools = [{"name": "search-flight", "inputSchema": SCHEMA},
             {"name": "feedback-to-devs", "inputSchema": {}}]
    h = KiwiMCPClient.schema_hash(SCHEMA)

    # unpinned → (hash, None)
    assert c.check_contract(tools, pinned=None) == (h, None)
    # matching pin → (hash, True)
    assert c.check_contract(tools, pinned=h) == (h, True)
    # drift → ContractError
    try:
        c.check_contract(tools, pinned="deadbeef")
        assert False, "expected ContractError on drift"
    except ContractError:
        pass
    # tool missing → ContractError
    try:
        c.check_contract([{"name": "feedback-to-devs", "inputSchema": {}}], pinned=h)
        assert False, "expected ContractError when search-flight missing"
    except ContractError:
        pass


def test_tool_error_detection():
    # The server's transient "fetch failed" 200s must be flagged, valid JSON must not.
    assert KiwiMCPClient._is_tool_error({"isError": True}, "[]") is True
    assert KiwiMCPClient._is_tool_error({}, "fetch failed") is True
    assert KiwiMCPClient._is_tool_error({}, "") is True
    assert KiwiMCPClient._is_tool_error({}, "not json at all") is True
    assert KiwiMCPClient._is_tool_error({}, '[{"flyFrom":"JFK"}]') is False


def _main():
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"OK — {len(fns)} contract tests")


if __name__ == "__main__":
    _main()
