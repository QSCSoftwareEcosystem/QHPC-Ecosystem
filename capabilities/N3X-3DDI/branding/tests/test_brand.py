"""Branding-engine invariants: 12 checks. Exit 0 only if all hold."""

from __future__ import annotations

import importlib.util
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ENGINE = os.path.join(os.path.dirname(_HERE), "src", "brand_engine.py")


def _load():
    spec = importlib.util.spec_from_file_location("brand_engine", _ENGINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    mod = _load()
    engine = mod.build_engine()
    banner = engine.banner()
    print(f"Branding engine:\n  banner: {banner}")

    inv = engine.invariants()
    for item in inv:
        print(f"  [{'OK' if item['ok'] else 'FAIL'}] {item['name']} ({item['detail']})")

    passed = sum(1 for i in inv if i["ok"])
    total = len(inv)
    print(f"\nBRAND: {passed} passed, {total - passed} failed")
    ok = passed == total == 12
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
