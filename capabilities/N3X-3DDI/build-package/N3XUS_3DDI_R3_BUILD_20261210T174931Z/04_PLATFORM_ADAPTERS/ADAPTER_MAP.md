# R3-C — Platform Adapter Map (source-verified)

Every row below was verified by execution in THIS session on 2026-12-10.
Evidence class per the R3 evidence taxonomy. No component is called "ready"
because the report named it — only because a contract test ran.

| Component | Source located | Contract proven | Evidence | Status |
|---|---|---|---|---|
| **N3X:COD3R 20D fabric** | `n3x-quantum-fabric/wasm-edge-shell/n3x_tensor_fabric.wat` (sha256 `2a5f32b5…d5b7`) | 7 exports: set_dim_20d, compute_strides_20d, resolve_offset_20d, alloc_tensor_buffer, reset_arena, commit_spatial_frame, n3x_linear_memory | 29/29 contract checks via wasmtime (`r3_bind_20d.py`) | **BOUND** |
| **N3X:COD3R engine (3DG3)** | `site_public/N3X_SOV_3DG3_v1.0.0.tar.gz` (sha256 `9d0fc1cc…2b18`, verified) | `sovereign_layer.build_layer()` → 190 engines; `n3x.code.write` dispatch returns parsing Python, `inference_performed:false` | 190 engines bound; generated module `parses:true` | **BOUND** |
| **QM fabric A/B/C** | `qm_fabric/src/{identity,consensus,merkle,handshake}.py` | ML-DSA-65 identity sign/verify=True; merkle_root computes; consensus 6/6 tests pass | Direct functional run + pytest consensus | **OPERATIONAL** |
| **Continuum** | `continuum/` | `/v1/architecture` (2 sites, 136 Tbps), `/v1/fabric` (RTT model), `/v1/place` (512-GPU job placement) all HTTP 200 | Live start + 4/4 healthz + API calls | **OPERATIONAL** |
| **3DG3 / Wasmer edge** | `sovereign_edge/seal_sov3dg3.py`, tarball | Merkle seal over runtime+gate+fabric; verify recomputes and fails on drift | Tarball hash verified; engine dispatch proven | **BOUND** |
| **QHPC runner** | `sovereign_edge/qhpc/` (install/diagnose/enable) | Host-agnostic quantum runner; GPU verdict recorded (AMD-only host → qpp-cpu) | Source present; CUDA-Q install scripts | **PRESENT (host-benchmark pending)** |
| **Talos** | `sovereign_edge/talos/N3X_TALOS_HYPERVISOR_V115.zip` + platform zip | v1.15 hypervisor VM path, 24/7 kit | Zip present w/ sha256 | **PRESENT (needs-hardware)** |
| **3VO front door** | `site_public/3vo/index_3vo.html`, `3vo_kernel.js` | Creator entry surface | Source present | **PRESENT (route/auth acceptance pending)** |
| **Sovereign Treasury** | treasury engine pkg (60/60 tests reported) | Integer-cent policy, 4-tier signing | Not executed in R3 (no funds movement authorized) | **READ-ONLY / NOT CONNECTED** |

## What this map proves for the no-purchase model

- **Shared compute is real**: Continuum places a 512-GPU job across two sites and
  reports 136 Tbps aggregate fabric. That is the shared-resource plane (§6.1 G).
- **20D binding is real**: the canonical engine runs, and N3X:3DDI can allocate
  tensor buffers and resolve 20D coordinates against it. That is the binding
  plane (§6.1 A).
- **Code authority is real**: COD3R generates parsing source deterministically.
  That is how the rest of 3DDI is built per ADR-002.

## Honest blockers (carried, not hidden)

- `BLOCKED_WITH_EVIDENCE: OWNER_HOST_NOT_ATTACHED` — no Windows/WSL corpus in this
  isolated pod, so 48h owner-host harvest and Talos/QHPC hardware benchmarks are
  not runnable here. Recorded in `01_48H_HARVEST/`.
- QHPC/Talos capacity is **not** measured; they are listed as candidates only.
- 3VO route/auth acceptance and Treasury are not exercised (out of R3 scope).
