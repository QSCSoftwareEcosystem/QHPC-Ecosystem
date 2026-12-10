# Threat model (R3 scope)

- Tenant isolation: path-prefix enforcement proven (A cannot read B).
- Fail-closed: 20D invalid rank -> 0; alloc failure -> 0; drift -> reject.
- No secrets in package (scan CLEAN).
- No network exposure, no production mutation, no payment rail.
- Residual: multi-tenant isolation is filesystem-prefix based here; a production deployment needs OS-level/container tenant boundaries.
