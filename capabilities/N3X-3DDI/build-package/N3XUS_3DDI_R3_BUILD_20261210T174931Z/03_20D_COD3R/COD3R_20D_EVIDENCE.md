# N3X:COD3R 20D — recovered and bound

- Source: `n3x-quantum-fabric/wasm-edge-shell/n3x_tensor_fabric.wat`
- SHA-256: `2a5f32b5cca69fa1268fba1dd5a5a49cf4e8ac4784956cc0d1d229a773d9d5b7`
- Contract test: 29/29 checks pass via wasmtime (`r3_bind_20d.py`).
- Exports: set_dim_20d, compute_strides_20d, resolve_offset_20d, alloc_tensor_buffer, reset_arena, commit_spatial_frame, n3x_linear_memory.
- Memory layout: dims@0, strides@256, frame_ptr@512, frame_len@516, rank@528, arena@4096.

## COD3R engine (code authority)

- `sovereign_layer.build_layer()` → 190 engines bound.
- `n3x.code.write` dispatch returns Python that parses, `inference_performed:false`, with full provenance.
