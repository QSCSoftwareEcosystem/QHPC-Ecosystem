# Reconciliation Workflow

This document defines the standard reconciliation workflow for PUABO:TRIO and its five stacks. It is a policy/process record. It does not, by itself, prove that any feature is implemented, deployed, or live-verified.

## Workflow

- **Recover:** Locate existing handoffs, execution receipts, campaign records, artifacts, and verification evidence before taking action.
- **Inventory:** Register the sources, versions, timestamps, identifiers, and hashes that are available.
- **Cross-reference:** Link directives to campaigns, handoffs, execution receipts, artifacts, and acceptance evidence.
- **Classify:** Record each status using the evidence available; distinguish owner-attested information from independently verified results.
- **Queue:** Identify only genuinely outstanding work, with its authority, prerequisites, and blockers.
- **Execute:** Perform only work that is explicitly authorized, outstanding, non-duplicative, and within protected boundaries.
- **Verify and seal:** Preserve raw outputs and produce a final reconciliation and checksum manifest.

Counts of messages, responses, campaigns, or published artifacts are inventory measures. They are not proof that each item represents a unique completed deployment.

## Preservation and safety requirements

- Use a preserve-first, additive-only approach. Do not delete, reset, rename, overwrite, or rewrite original evidence or lineage.
- Do not repeat completed campaigns or resend a handoff merely because a receipt is unavailable in the current workspace.
- No production infrastructure changes are authorized by this document.
- Do not use blind `kubectl apply`, restart K3s, or change DNS, SSL, certificates, or routing.
- Do not introduce Docker or PM2 where zero-Docker/PM2 compliance is required.
- Do not replace protected Q-AXIS, image, WASM, or cryptographic components.
- Keep Card 7 protected. No bridge execution, dispatcher or guard modification, arming, or dispatch without separate explicit owner authorization.
- Do not mutate the DSWF-RWA ledger. Its live snapshot is a separate owner-host evidence task.
- Treat owner-host evidence limitations separately from owner-attested status; do not downgrade unrelated completed work.
- Git may support provenance, but it is not the platform's source authority or a completion gate.

## Current project status

The supplied handoff states `PLATFORM_LAUNCH_HISTORY: BUILT_AND_LAUNCHED` and identifies a November 13 master closeout and 48-hour progress scan as required evidence inputs. Those statements should remain linked to their original records and labeled according to their evidence source. They are not independently verified by this document.

The actual runtime, framework, commands, integrations, and repository implementation should be documented here only after they have been inspected and confirmed.

## Engineering documentation

For significant workflow or architecture decisions, record the context, decision, alternatives, and consequences in an architecture decision record. Document verified setup, test, and operational procedures as they are established; do not publish placeholder commands as if they were executable.

## Contributions

A change proposal should state its purpose, affected workflows, evidence impact, authorization requirements, and tests. Changes to status semantics, evidence handling, or protected boundaries require explicit review.

## License

See the repository's [LICENSE](LICENSE) file for the applicable terms.
