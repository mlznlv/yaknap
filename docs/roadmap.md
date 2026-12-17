# Roadmap

Status: design stage. All release targets below are planned, not shipped. No dates are promised before engineering estimates and qualification evidence.

## Objective

Reach a stable, independently installable, self-hosted runtime that runs configurable bounded engineering workflows, supports compatible external capabilities without core edits, and preserves authority, recovery and evidence. Stable means the documented contracts and supported capabilities are qualified; it does not mean every integration or execution pattern is supported.

| Target | Depends on | Release outcome / exit gate |
| --- | --- | --- |
| v0.1 — Technical preview | Accepted design | Install a wheel on a qualified platform. Demonstrate one authorized real workflow with an agent operation, verified outcome and scoped observable effect. Record backend decision after the durability spike; publish known limitations. No unattended-production claim. |
| v0.2 — Recoverable runtime | v0.1 | On the same path, prove restart, bounded waits, pause/cancel, current authorization, durable evidence, no duplicate effect under fault injection, and backup/restore. |
| v0.3 — Configurable workflows and extensions | v0.2 | Execute two materially different workflows (one without source control), add a previously unknown role by configuration, and install a second compatible implementation separately without changing the core wheel. Publish versioned config and SPI contracts. |
| v0.4 — Bounded multi-scope operation | v0.3 | Demonstrate concurrent work across two independent scopes, shared capacity, priority/fairness and backpressure; qualified policy-driven effects with optional approval, independent evidence and stale-input rejection. |
| v1.0 — Stable release | v0.4 | Clean installation, documented supported integrations/platforms and limits, locked and audited release artifacts, diagnostics/status, durable audit and telemetry export, tested upgrade/rollback, full applicable negative/contract tests and published compatibility/support policy. |

Versions are target milestones, not commitments to feature count or release date. A milestone closes only with observed evidence against [verification scenarios](design/verification.md). Failed gates block the relevant release or require an explicit reduction of documented scope; planned items are not reported as supported. The [implementation sequence](implementation-v0.1.md) decomposes these outcomes into vertical slices.

## Completion boundary

v1.0 is the finite goal of this roadmap. A user can install the product, configure distinct bounded workflows and roles, connect qualified extensions, operate multiple scopes within documented capacity, observe and recover work, and enable only policy-qualified effects. No repository, provider or delivery process is mandatory.

Outside v1.0: distributed control plane, parallel nodes within a run, nested workflows, hosted multi-tenant service, unrestricted self-modification, automatic production deployment, arbitrary execution of configuration, unlimited retries/spending, and universal provider compatibility. These are non-goals for this roadmap, not a promised subsequent release.
