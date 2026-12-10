# N3X:3DDI — integration record (PUABO:TRIO:3VO)

This tree is the **QSC `QHPC-Ecosystem` framework** with the **N3X:3DDI** build
integrated as first-class capabilities. The framework's own `README.md`, contracts
and tooling are unchanged; N3X content is additive under `capabilities/N3X-3DDI/`.

## Proof of framework execution (run, not asserted)

Validated inside this tree with the framework's own CLI:

```
qhpc contract validate capability  capabilities/N3X-3DDI/tensor-fabric/qhpc-capability.yaml  -> valid
qhpc contract validate capability  capabilities/N3X-3DDI/branding/qhpc-capability.yaml       -> valid
qhpc contract validate artifact-type artifact-types/n3x-spatial-frame-artifact-type.yaml     -> valid
qhpc registry build --source capabilities --output capabilities/N3X-3DDI/FULL_FRAMEWORK_REGISTRY.yaml
      -> 19 capabilities (17 framework + 2 N3X)
qhpc registry validate capabilities/N3X-3DDI/FULL_FRAMEWORK_REGISTRY.yaml -> valid (19 capabilities)
```

The two N3X entries in the federated registry:

- `n3x-3ddi-tensor-fabric` — 20D tensor fabric bind (29/29 contract checks)
- `n3x-brand-identity` — Branding engine (12/12 identity invariants)

## What is integrated

| Path | Contents |
|---|---|
| `capabilities/N3X-3DDI/tensor-fabric/` | 20D tensor-fabric capability (qhpc/v1) |
| `capabilities/N3X-3DDI/branding/` | Branding engine + source (n3x_brand.py, brand kernel) |
| `capabilities/N3X-3DDI/build-package/` | Sealed R3 build (59 files, SHA256SUMS) |
| `capabilities/N3X-3DDI/R3_BRINGFORWARD_LINEAGE.json` | 12/12 recovered surfaces, hashed |
| `capabilities/N3X-3DDI/FULL_FRAMEWORK_REGISTRY.yaml` | 19-capability federated registry |
| `artifact-types/n3x-spatial-frame-artifact-type.yaml` | N3X output artifact type |

## Governance

The repository is registered in `ecosystem.yaml`. Publishing into
`QSCSoftwareEcosystem/QHPC-Ecosystem` requires an org-admin push (the automation
token is read-only on the org). Everything here validates locally with the
catalog entry present.

## Honest status

- Deterministic only; performs no inference.
- No production deployment or commercial launch is claimed here.
