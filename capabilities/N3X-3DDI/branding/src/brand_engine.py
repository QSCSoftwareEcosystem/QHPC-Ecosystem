"""N3X Branding engine — framework engine for identity, palette and geometry.

Wraps the canonical brand (`n3x_brand.py` + `3vo_brand_kernel.json`) as a
deterministic engine with a dispatch interface and invariant checks, so the
brand is a first-class engine in the N3X:3DDI framework rather than a loose
file. Deterministic: performs no inference.
"""
from __future__ import annotations

import os
import json
import hashlib

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load_kernel():
    with open(os.path.join(_HERE, "3vo_brand_kernel.json")) as f:
        return json.load(f)


def _load_brand_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "n3x_brand", os.path.join(_HERE, "n3x_brand.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class BrandEngine:
    id = "n3x.brand.identity"
    family = "brand"
    deterministic = True
    performs_inference = False
    capabilities = ("brand.identity", "brand.palette", "brand.geometry")

    def __init__(self):
        self.brand = _load_brand_module()
        self.kernel = _load_kernel()

    def identity(self) -> dict:
        return self.brand.stamp()

    def banner(self) -> str:
        return self.brand.banner()

    def palette(self) -> dict:
        return self.kernel.get("palette", {})

    def geometry(self) -> dict:
        return self.kernel.get("geometry", {})

    def state_vocabulary(self) -> dict:
        return self.kernel.get("state_vocabulary", {})

    def kernel_sha256(self) -> str:
        p = os.path.join(_HERE, "3vo_brand_kernel.json")
        return hashlib.sha256(open(p, "rb").read()).hexdigest()

    def invariants(self) -> list[dict]:
        """Identity invariants that must always hold. Each returns ok+detail."""
        ident = self.identity()
        geo = self.geometry()
        results = []
        # 55-45-17 marker present and sums to 117
        results.append({"name": "marker_is_55_45_17",
                        "ok": ident["marker"] == [55, 45, 17],
                        "detail": str(ident["marker"])})
        results.append({"name": "marker_sum_117",
                        "ok": sum(ident["marker"]) == 117,
                        "detail": str(ident["marker_sum"])})
        # geometry declares 3 chevrons, 20 nodes (the 20D fabric signature)
        results.append({"name": "three_chevrons",
                        "ok": geo.get("chevrons") == 3,
                        "detail": str(geo.get("chevrons"))})
        results.append({"name": "twenty_nodes_20d",
                        "ok": geo.get("node_count") == 20,
                        "detail": str(geo.get("node_count"))})
        # capability and not_claimed are both present (honesty pair)
        results.append({"name": "capability_present",
                        "ok": bool(ident.get("capability")),
                        "detail": "present" if ident.get("capability") else "MISSING"})
        results.append({"name": "not_claimed_present",
                        "ok": bool(ident.get("not_claimed")),
                        "detail": "present" if ident.get("not_claimed") else "MISSING"})
        return results

    def dispatch(self, capability: str, payload: dict | None = None) -> dict:
        if capability == "brand.identity":
            return {"output": self.identity(), "inference_performed": False}
        if capability == "brand.palette":
            return {"output": self.palette(), "inference_performed": False}
        if capability == "brand.geometry":
            return {"output": self.geometry(), "inference_performed": False}
        if capability == "brand.invariants":
            inv = self.invariants()
            return {"output": {"invariants": inv,
                               "all_ok": all(i["ok"] for i in inv)},
                    "inference_performed": False}
        raise ValueError(f"unknown capability: {capability}")


def build_engine() -> BrandEngine:
    return BrandEngine()
