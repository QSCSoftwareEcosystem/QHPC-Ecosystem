# Software bill of materials (R3 build)

- Python stdlib only for domain/economics/microbuild code.
- wasmtime (Python package) — used ONLY to execute the owner's existing 20D WAT in contract tests; not a shipped runtime dependency of N3X:3DDI.
- Node 24 present in pod (not required by the build).
- No Docker, no PM2, no external services.
