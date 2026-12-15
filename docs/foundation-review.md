# Independent foundation review — 2026-12-15
Original PR #1: 44 changed files; merge e4ea558060df91daeb8b04aa8a9a1ee9e86dfe93 predates this review. Original CI run 49619326035 passed. Review covered original diff in full.
| Files | Finding / disposition |
|---|---|
| README, SECURITY | Clearly experimental; add license and review link |
| 15 ADRs | Proposed only; generic acceptance text needs detailed implementation evidence in later PRs |
| 10 diagrams | Missing failure branches and planned/implemented distinction; revised |
| Kubernetes README, 5 base files | Unpinned placeholder and missing secret/PVC; scale zero, document provisioning, add API key; service and deny policy retained |
| Kinference README | Upstream alpha.8 tagged README checked; actual version tuple untested |
| 4 policy files | Default deny but pool isolation missing; add trusted pool tenant and negative tests; not wired |
| benchmark README, script, unit test | Redirect, cleartext, invalid response, warmup gaps; hardened and tests expanded |
| threat model, observability | Conceptual; real telemetry and adversarial tests outstanding |
| CI workflow | Original rendering only; expand tests and static checks |
Remaining gates: real GPU/model and digest validation, server-side Kubernetes validation, CNI enforcement, image vulnerabilities, runtime identity/gateway/quota integration, Kinference compatibility and HA, full benchmark corpus, reproducible Mermaid rendering and visual review. Not production-ready. No merge performed by reviewer.
