#!/usr/bin/env python3
"""run_unit.py — run the network-free unit suite (for CI / quick checks).

Runs every test_*.py module's test_ functions. Excludes parity_diff.py, which
needs a live DB read (run it manually: `python tests/parity_diff.py LIS MAD`).
Exit 0 if all pass, 1 otherwise.
"""
import importlib
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

MODULES = ["test_dates", "test_contract", "test_gate", "test_abort", "test_fanout_windows"]


def main():
    total = failed = 0
    for modname in MODULES:
        mod = importlib.import_module(modname)
        for name in sorted(dir(mod)):
            if not name.startswith("test_"):
                continue
            fn = getattr(mod, name)
            if not callable(fn):
                continue
            total += 1
            try:
                fn()
                print(f"PASS {modname}.{name}")
            except Exception:
                failed += 1
                print(f"FAIL {modname}.{name}")
                traceback.print_exc()
    print(f"\n=== {total - failed}/{total} passed ===")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
