# Owner Acceptance Checklist — N3X:3DDI R3

Build: 20261210T174931Z

- [x] 1. 20D identified by source+version and contract bound+tested
      evidence: 29/29 contract checks; source sha 2a5f32b5
- [x] 2. COD3R engine identified by registry + callable contract
      evidence: 190 engines; n3x.code.write dispatch proven
- [x] 3. Service adapters source-verified, no duplicate control plane
      evidence: QM/Continuum/3DG3 verified; reused not rebuilt
- [x] 4. One deterministic checksum-addressed output
      evidence: sha 5593696593f234 identical across runs
- [x] 5. Constraint tests catch injected incompatibility
      evidence: Crown-Link physical unit rejected from synthetic build
- [x] 6. Resource costs measured or declared estimates w/ assumptions
      evidence: declared assumed rates + low/high sensitivity
- [x] 7. One Micro Build from pinned Master, isolated from tenants
      evidence: 11/11 isolation checks
- [x] 8. Micro Build export/restore preserves provenance
      evidence: export provenance + byte-identical restore
- [x] 9. No-purchase analysis identifies substitutions + residual
      evidence: 10/12 virtualisable; residual physical stated per unit
- [x] 10. 80/20 integer cents, no unauthorized money movement
      evidence: 75 edge cases; no payment rail
- [x] 11. Dependencies/licenses/rights/security reviewed
      evidence: SBOM + threat model + secret scan CLEAN
- [x] 12. Protected systems + sealed evidence unchanged
      evidence: read-only; no reseal; original ledger untouched
- [x] 13. Tests list commands, timestamps, exit codes, output hashes
      evidence: TEST_MATRIX.json captures all

## Owner decisions still required
- Approve any production deployment (not done in R3).
- Provide owner-host corpus to complete the 48h WSL/PowerShell harvest.
- Decide commercial terms for Micro Build purchase (80/20 defined, not launched).
- Confirm historical GitHub token rotation status.
