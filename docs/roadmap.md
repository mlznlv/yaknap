# Roadmap

Status: planned milestones. GitHub issues will be the implementation backlog. This page is not a claim that any capability is available.

| Milestone | Outcome | Acceptance |
| --- | --- | --- |
| 0 — Repository foundation | Public docs, contribution policy, security boundary and brand | Reviewed repository setup; no private data or executable claims |
| 1 — Safe extraction | Move reviewed application logic into a standalone package without importing private history | Preserved behavior and regression evidence; secret and license audit |
| 2 — Isolated pilot | One authorized issue produces one independently verified PR on a dedicated runner | Exact-revision checks, interruption recovery, no client-device dependency |
| 3 — Durable orchestration | Shared provider waits, checkpoints, persistent agent contracts | Bounded retries, no duplicate PRs, recovery and actionable blockers |
| 4 — Multi-project scheduling | Private registry and common queue with adapter contracts | Two projects with one runtime, fair scheduling and safe admission |
| 5 — Quality and delivery | Risk-proportional QA and selective owner approval | Routine verified PRs merge under enabled policy; mandatory gates cannot be bypassed |
| 6 — Observability and dogfooding | Complete per-task audit; develop Yaknap using a pinned stable version | Trace real runs; qualify new runtime releases independently before installation |
| 7 — Portability | Second real provider adapter | No changes to core orchestration semantics; equivalent policy guarantees |

Public releases follow reproducible verification. Do not add speculative platforms, broad plugin systems or infrastructure before an observed requirement justifies them.

## Non-goals for the first release

- A hosted multi-tenant SaaS service.
- Automatic production deployment.
- Unlimited retries or automatic spending.
- Support for every tracker or model provider.
- Unrestricted autonomous self-modification.
