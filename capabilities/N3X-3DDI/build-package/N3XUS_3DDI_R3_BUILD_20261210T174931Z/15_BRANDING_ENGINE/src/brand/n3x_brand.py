"""n3x_brand.py — the canonical identity of this build. One source of truth.

The name is N3X:SOV:3DG3. It is the final, locked version of the sovereign edge
fabric: the 55-45-17 gate, the zero-egress gateway, the COD3R-synthesised
runtime guards, and the Wasmer/Edge.js application runtime, together.

Every surface that names this build imports these values rather than repeating
the string, so a version bump is one edit and the seal verifies the same number
everywhere. Do not hardcode "N3X:SOV:3DG3" anywhere else.
"""
from __future__ import annotations

BRAND = "N3X:SOV:3DG3"
BRAND_LONG = "N3X:SOV:3DG3 — Sovereign Edge Fabric"
VERSION = "1.0.0"

# The immutable law markers this build implements.
MARKER = (55, 45, 17)
MARKER_SUM = sum(MARKER)  # 117 — a protocol marker, never the check

# One-line honest capability statement, used in receipts and status output.
CAPABILITY = (
    "gate (55-45-17 + HMAC), zero-egress gateway, COD3R runtime guards, "
    "Wasmer/Edge.js application runtime"
)

# What this build does NOT claim. Kept beside CAPABILITY so no reader can take
# one without the other.
NOT_CLAIMED = (
    "no model weights / no inference (inference_performed is false everywhere); "
    "local Wasmer cannot serve-to-host and deny egress at once"
)


def stamp() -> dict:
    """A receipt-shaped identity block. Same field set everywhere."""
    return {
        "brand": BRAND,
        "brand_long": BRAND_LONG,
        "version": VERSION,
        "marker": list(MARKER),
        "marker_sum": MARKER_SUM,
        "capability": CAPABILITY,
        "not_claimed": NOT_CLAIMED,
    }


def banner() -> str:
    return f"{BRAND} v{VERSION}  [{MARKER[0]}-{MARKER[1]}-{MARKER[2]}]"


if __name__ == "__main__":
    import json
    print(banner())
    print(json.dumps(stamp(), indent=2))
