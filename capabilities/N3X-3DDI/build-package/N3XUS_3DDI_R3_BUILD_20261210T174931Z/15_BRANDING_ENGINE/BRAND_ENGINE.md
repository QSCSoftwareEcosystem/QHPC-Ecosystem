# Branding engine (framework engine)

`src/brand/brand_engine.py` wraps the canonical brand as a deterministic
engine with a dispatch interface and identity invariants:

- `identity()` — brand N3X:SOV:3DG3, version, marker (55,45,17), sum 117
- `palette()` — void/ink/cyan/violet palette from the brand kernel
- `geometry()` — 3 chevrons, 20 nodes (the 20D fabric signature)
- `invariants()` — 6 checks, all must hold
- `dispatch(capability)` — brand.identity / palette / geometry / invariants

Registered as qhpc/v1 Capability `n3x-brand-identity` (contract-valid).
Tests: `tests/test_brand.py` — 12/12 pass.

Sources carried forward: `n3x_brand.py` (sha 311e9b10…) and
`3vo_brand_kernel.json` (sha 70c93f53…).
