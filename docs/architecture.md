# Architecture

Status: proposed target; no executable runtime in this repository yet.

The [v0.1 technical design proposal](superpowers/specs/2026-12-17-runtime-v0.1-design.md), [configuration contract](configuration-v1.md) and [implementation sequence](implementation-v0.1.md) expand this overview. They require review before implementation. The workflow engine is configuration-driven; software delivery is one capability/preset, not a fixed sequence or mandatory outcome.

## Boundaries

Yaknap owns work admission, scheduling, orchestration, agent execution contracts, recovery, verification, delivery policy and execution evidence. A deployment repository owns concrete infrastructure, service supervision, credentials and private project configuration.

The initial architecture is a modular monolith, not a collection of distributed services. GitHub is the first adapter, not a dependency of core policy.

```mermaid
flowchart TB
    A["Product / work management"] --> B["WorkTracker port"]
    B --> C["Application: admission, scheduling, workflows"]
    C --> D["Domain: task, authorization, risk, run, evidence"]
    C --> E["AgentExecutor / ExecutionEnvironment"]
    C --> F["CodeHost / CIProvider / IdentityProvider"]
    C --> G["RunStore / telemetry"]
    E --> H["Isolated execution adapters"]
    F --> I["GitHub adapter first"]
    G --> J["State, artifacts and observability"]
```

## Contracts

| Port | Responsibility |
| --- | --- |
| WorkTracker | Normalized work items, dependencies, priority and execution intent |
| CodeHost | Branches, change requests, exact-revision publication and authorized merge |
| CIProvider | Required checks and exact-revision results |
| IdentityProvider | Trusted actor identity and authorization evidence |
| AgentExecutor | Bounded agent invocation, structured outcomes and supported recovery |
| ExecutionEnvironment | Isolated workspaces, deterministic commands and resource constraints |
| RunStore | Authoritative execution state, durable checkpoints and idempotency |

Capabilities must be validated explicitly. An unsupported authorization or verification guarantee disables the corresponding operation rather than weakening policy. Core types use stable task and run identities, independent of external tracker IDs and labels.

## Runtime semantics

An enabled project supplies a versioned execution contract: source and tracker adapters, base revision, verification entrypoints, required checks, role routing, permissions and delivery policy. A global scheduler orders authorized and unblocked tasks by priority, dependencies and available capacity; project WIP limits and fair scheduling prevent starvation. Provider cooldowns are shared by the affected account/provider scope.

Agent work is isolated per task and role. A failure preserves safe checkpoints and produces a bounded repair or explicit terminal outcome. Quota waits do not consume implementation retry budgets. Use only supported recovery and authentication mechanisms; no automatic purchase or paid fallback.

## Verification and release

Every change uses deterministic checks and independent review. Risk-proportional workflows add independent acceptance or design review where required. Independent evidence is tied to the exact candidate revision. Changes invalidate stale evidence.

Routine verified changes can be automatically merged only under an explicitly enabled, qualified project policy. Required owner decisions, permission changes and other mandatory gates cannot be cleared by an agent. The merge controller is deterministic. Production deployment and runtime upgrades are separate decisions.

## Observability

Runtime state is authoritative for current activity. Structured events describe history; durable artifacts retain concise plans, assumptions, tests, findings and outcomes. Dashboards are read-only projections. Do not retain raw prompts, credentials, private reasoning or unnecessary transcripts.

## Evolution

Extract and qualify existing behavior before refactoring. Prove a second project and later a second adapter before generalizing interfaces. Keep deployment-specific configuration and sensitive history outside this public repository.
