# 0001 — Durable execution

Status: proposed; backend selection gate remains open until the walking-skeleton spike.

## Context and decision drivers

Need bounded configurable graphs, durable attempts/results, waits, restart, reconciliation of external effects, versioned in-flight runs, self-hosted operation and a maintainable support horizon. Yaknap must retain authority, evidence and resource policy regardless of backend.

## Considered options

| Option | Failure and version model | Operations / maturity |
| --- | --- | --- |
| Narrow custom coordinator + SQLite | Explicit transactions, persisted step results and effect reconciliation; own state/version compatibility and fault tests | No extra service; SQLite mature, custom recovery code costly; SQLite public domain |
| Embedded DBOS | Durable workflow/step results, waits and recovery; verify application version and dynamic graph behavior, effect idempotency remains application responsibility | Python library with SQLite/PostgreSQL support; verify current license, release/support policy and dependency footprint |
| Temporal | Durable history/replay, deterministic workflows, versioned workers and retried activities | Mature ecosystem, separately operated service and persistence; verify supported server/SDK releases and MIT license for selected components |
| Restate / Hatchet | Durable invocation or task execution and retries; verify graph, upgrade, idempotency and authorization integration per candidate | Additional service and state; verify selected version/license/support; Hatchet self-hosting requires PostgreSQL |

No LTS guarantee is assumed for an engine merely because it is mature. Confirm the selected artifact license and maintenance policy during the spike. External engines are not categorically prohibited.

## Decision

Use a minimal reference reconciliation implementation as a testable baseline, not a commitment to build a general-purpose workflow engine. Before expanding recovery infrastructure, compare it against embedded DBOS with the same vertical fixture. Evaluate external engines when evidence indicates distributed execution or operational requirements justify their service footprint. Select the least costly option that satisfies all invariant tests; amend this ADR with observed results and exact versions before durable-runtime implementation expands.

Persist deterministic transitions and immutable graph/contract versions. Record completed activities; interrupted activities may repeat under finite policy, using stable effect IDs and reconciliation. Neither a custom outbox nor an engine implies exactly-once remote mutations. Keep domain admission/evidence policy outside backend-specific APIs. Internal backend boundaries remain replaceable without advertising a public storage SPI.

## Validation gate

For both baseline and embedded candidate: one real bounded path, interruption at three effect windows, durable wait/stop, restart with no duplicate effect, old-version active run handling, restore, bounded resources, failure behavior and operational footprint. Record support/licensing, reproducibility, actual versions and implementation complexity. If neither satisfies the contract, evaluate another backend or narrow the release; do not silently weaken invariants.

## References

[DBOS workflows](https://docs.dbos.dev/python/tutorials/workflow-tutorial), [Temporal worker versioning](https://docs.temporal.io/production-deployment/worker-deployments), [Hatchet self-hosting](https://docs.hatchet.run/self-hosting), [Restate documentation](https://docs.restate.dev/), [SQLite atomic commit](https://www.sqlite.org/atomiccommit.html).
