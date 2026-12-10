# Host Access Attestation

- Attested at: 2026-12-10T17:49:55Z
- Runtime: isolated GKE cloud pod
- hostname: runtime-excdxjoaxomfkgyf-7858df79bc-bzvhg
- kernel: Linux 6.8.0-1055-gke (GKE)
- cgroup: 0::/init.scope (Kubernetes pod)
- user: openhands uid=10001
- WSLInterop: ABSENT
- wsl.exe: NOT FOUND
- powershell.exe: NOT FOUND
- /mnt/c: ABSENT

## Verdict

`BLOCKED_WITH_EVIDENCE: OWNER_HOST_NOT_ATTACHED`

This session is an isolated cloud pod. It cannot read the owner Windows/WSL
corpus. Per the R3 directive, it does NOT simulate host access. The accessible
portion of the 48h evidence (workspace git + conversation logs + published
report) is captured below.
