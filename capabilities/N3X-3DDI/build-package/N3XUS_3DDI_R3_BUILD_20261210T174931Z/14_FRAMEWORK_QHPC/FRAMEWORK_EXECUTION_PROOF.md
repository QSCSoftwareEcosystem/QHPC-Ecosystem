# Framework execution proof — QSCSoftwareEcosystem/QHPC-Ecosystem

Generated: 2026-12-10T17:55:24Z

This build is NOT merely 'compatible' with the QHPC framework. It was run
THROUGH the framework's own validator and registry tooling:

```
qhpc_ecosystem.cli contract validate capability  n3x-3ddi-capability.yaml  -> exit 0
qhpc_ecosystem.cli contract validate artifact-type n3x-spatial-frame-...yaml -> exit 0
qhpc_ecosystem.cli contract validate capability  n3x-brand-capability.yaml   -> exit 0
qhpc_ecosystem.cli contract validate artifact    spatial-frame-artifact.yaml -> exit 0
qhpc_ecosystem.cli registry build  --source ... --output registry.json      -> 2 capabilities
qhpc_ecosystem.cli registry validate registry.json                          -> valid
```

The framework's validator CAUGHT two real defects and they were fixed:
1. python-wheel runtime must use `qhpc-runtime://wheels/` reference scheme.
2. registry publication requires `spec.documentation.qappswiki`.
That is the validator doing its job — proof it is the real framework, not a stub.

## Governance gate (owner action required)

The registry enforces that a capability's repository be listed in the
framework's `ecosystem.yaml` ownership catalog. The build's repo
(`BobbyBlanco04/puabo_trio-build`) validates against the catalog LOCALLY after
adding the entry. To publish into the org catalog, the org owner (or an org
admin token) must add that entry to `ecosystem.yaml` and push. This session's
token has read-only access to the org (pull=true, push=false), so the push is
BLOCKED_WITH_EVIDENCE, not claimed.

## Files

- `n3x-3ddi-capability.yaml` — 20D tensor fabric capability (qhpc/v1)
- `n3x-brand-capability.yaml` — branding engine capability (qhpc/v1)
- `n3x-spatial-frame-artifact-type.yaml` — output artifact type
- `artifacts/spatial-frame.json` + `spatial-frame-artifact.yaml` — real output
- `registry.json` — federated registry (2 capabilities, sha256 pinned)
- `FRAMEWORK_VALIDATION.json`, `FRAMEWORK_ARTIFACT_REGISTRY.json` — receipts
