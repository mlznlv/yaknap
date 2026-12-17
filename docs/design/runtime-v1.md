# Runtime design v1

Status: proposed for architecture review. Versioned schemas, precise signatures and executable acceptance tests follow approved slice designs.

## Scope and alternatives

A single supervised control plane, modular application and bounded isolated execution form the first baseline. Qualify a finite sequential graph with typed conditional transitions and bounded repair, durable state, configurable roles, supported source/execution/effect capabilities and verified outcomes. Parallel DAGs, distributed coordination, nested graphs and additional adapters are extensible capabilities, not assumed current support. Support multiple configured project identities from the start; qualify capacity/concurrency and cross-project fairness incrementally, not by encoding one project into the model.

Provider-specific scripts couple policy, state and integrations. A distributed engine adds infrastructure and operational complexity before required. Choose a modular monolith with persistent reconciliation and typed ports; preserve the option to replace execution or persistence mechanisms behind contract tests. Standard-library domain dataclasses, typed boundaries, SQLite and an explicit composition root are proposed. See [dependency policy](../dependencies.md) and [extension contracts](../extensions.md).

## Domain and ownership

| Entity | Contract |
| --- | --- |
| Project / WorkRef | Stable internal scope and work IDs; external adapter instance plus immutable external identity |
| WorkSpec / Generation | Canonical material scope, requirements, dependencies, exclusions and outcome contract; changes create a new generation |
| Authorization | Trusted actor/event, scope digest, applicable policy, qualification and revocation |
| WorkflowSnapshot | Versioned resolved graph, role bindings, config and trusted instructions/skills |
| Run / StepAttempt | Stable IDs, pinned snapshot, state, node, attempt, fenced claim and deadlines |
| CapacityGroup | Operator-defined shared resource identity and availability, not a hardcoded provider enum |
| Evidence | Typed outcome, trusted producer, scope, config/policy/harness and relevant input/outcome revision |
| EffectIntent | Unique desired bounded external action with expected state and reconciliation status |
| ArtifactRef | Immutable content digest, kind, bounded size, access scope and storage reference |

Opaque generated IDs, UTC wall-clock timestamps, monotonic measured durations and versioned canonical serialization with golden tests. External rename does not change internal identity. Work intent is not execution state. Capability-specific output data is typed/versioned by its contract; do not make a code branch, PR or provider session a mandatory field in generic Run.

## Admission and policy

Resolve and qualify configured source, identity, workspace, integrations, capabilities and operator policy. Authorize exact material scope using trustworthy evidence; if event ordering or scope binding is insufficient, require a trusted explicit authorization or refuse dispatch. Distinguish submission from execution permission. Relevant config or scope changes invalidate authorization/qualification as appropriate. Revalidate current authority and revocation at dispatch, resume and privileged effects.

Policy predicates apply independently of workflow graph. Apply hard resource ceilings, identity, isolation, allowed operations, independent evidence where required, and current approvals for consequential effects. A graph may omit code-host capabilities entirely; it cannot rename a prohibited effect or clear an obligatory gate. An outcome is accepted only when its typed contract and required evidence are satisfied.

## Workflow semantics

A graph has arbitrary node IDs, registered step kinds, typed bindings, required inputs/outputs, finite time/resource bounds and typed outcome transitions. Engine is ignorant of business-specific roles and effect types. Initial primitives: invoke registered operation, evaluate evidence, await external condition, and terminate with typed outcome. Domain behavior lives in registered step handlers, which may call authorized executor, command or effect ports. No arbitrary executable expressions.

Validate schema, reachability, reference resolution, output/next-input compatibility and bounded cycles before activation. Each cycle has an explicit finite traversal/repair budget; each wait has a deadline or explicit operator-blocked state. Missing output or unknown result is failure/inconclusive, not success. Keep presets outside core. A completed workflow need not merge code. An externally delivered outcome must be observed at the relevant target.

## Scheduler and state

Maintain scheduling status independently of current node, wait reason and external effect/outcome status.

| Status | Meaning |
| --- | --- |
| READY | Admitted, eligible, unclaimed |
| RUNNING | Fenced claim executing or collecting a step |
| WAITING | Nonterminal wait with reason and next eligibility |
| BLOCKED | No safe automatic continuation; explicit authorized resolution |
| DONE | Observed accepted terminal outcome |
| FAILED | Irrecoverable failure or exhausted finite budget |
| CANCELLED | Terminal cancellation; reconcile outstanding effects |

Separate hold/pause from cancellation. Persist active generation, claim fence, attempt, artifacts, deadline, capacity and transition reason. One active run per authorized work generation. On hold stop new work/effects, supervise termination and checkpoint if safe; resume only with current valid authority.

Reconciliation tick: recover uncertain actions and active jobs; refresh qualification and authorization; reconcile parked work and external outcomes; derive eligible set; atomically reserve capacity and claim; dispatch bounded work; commit results/events. Failed authoritative refresh prevents sensitive work. Respect dependencies, detect cycles, configurable priority, capacity and deterministic tie-break. Fairness, aging and per-project limits are policy/scheduler inputs, not vendor rules. Release execution capacity on waits, retain ownership of generation and accepted artifacts. Shared capacity cooldown applies to affected bindings; unknown reset remains unknown, use bounded configured backoff. Quota waits are not task repair attempts.

## Persistence and remote effects

Local SQLite initially; explicit transactions, foreign keys, durable synchronous writes, bounded busy behavior and local persistent storage. Single coordinator writer; workers return structured results through ports. Do not hold DB transactions across external calls. Use schema migrations and compatible-version checks.

Logical records: scope/qualification, work/generation, run, attempt, claim/capacity, evidence/artifact, effect intent, event/outbox and schema version. Unique normalized identity, active generation and effect identity constraints. State updates verify expected version/fence and atomically commit related action intent and event. Artifacts are durable immutable staged content, finalized before state references; verify digests and reconcile orphan files.

No exactly-once claim across remote systems. Persist intent before effect. Use stable effect key and expected remote state. On timeout/crash reconcile authoritative external outcome: record matching effect, retry only after proven absence within current authority/bounds, or block on ambiguity. A stale claim cannot act through privileged gateway; lease expiry alone does not prove a process stopped. Confirm termination or quarantine before replacing a writer.

Checkpoint safe partial results and required context, including opaque session reference only where supported. Resume compatible task/role/account/workspace session if qualified; otherwise use safe checkpoint with new bounded invocation. Do not conflate replaying a step with resuming an agent session. Separate auth, quota, transient failure, invalid output, actual task failure and blockers. Respect provider terms and resource ceilings; never automatically acquire additional spending or evade limits.

Back up state and matching artifact manifest consistently, verify restoration. Stop new effects on state write failure. Migrate only supported schemas with tested recovery; reconcile effects already accepted remotely before fallback.

## Security and verification

Treat external work, candidate source, local project instructions, tool output and agent results as untrusted. Keep trusted policy, role instructions, secrets, evidence and control state outside candidate write access. Separate candidate writer, independent verification, execution gateway and privileged effect authority. Use qualified isolation and bounded inputs/outputs. Prompts and tool lists do not establish OS security.

A requested effect must match the configured operation, approved scope, current qualification and claim, expected revision/state, resource and evidence requirements. Validate actual capability and evidence producers, not self-reported authority. Required independent verification cannot be satisfied by the same actor who controls the candidate. A source-integration capability must revalidate exact candidate and applicable target revision, required checks and policy before completion. If target-state races cannot be prevented, disable automatic integration. Source integration and deployment are separate effects.

## Observation and operation

Export versioned committed events with stable IDs, timestamps, scope, step, attempt, reason, actual duration, outcome and safe evidence references. Use nullable actual usage; unknown is not zero. Export at least once with event ID deduplication. Keep current-state projections distinct from history. Observability never grants mutation authority. Configurable bounded retention, redaction and access scope; no raw prompts, credentials, private reasoning or unrestricted transcripts.

Provide an inactive initializer, configuration validation/explanation, qualification diagnostics, supervised execution, status, inspection and authorized stop/resume/cancel. Mutations use audited coordinator requests or exclusive offline operations. No uncontrolled concurrent DB writes.

## Qualification

Prove each capability by contract tests plus observed execution on a supported platform. A first release requires a clean independently installable artifact, validated configuration, two different workflows (including one without source-control dependencies), a previously unknown role, compatible separately packaged extension, recovery and no unauthorized effects. Test shared waits, restart, duplicate effects, missing/stale evidence, revoked authority, invalid config, candidate tampering and storage failure. Prove import boundaries mechanically. Qualify automatic consequential effects separately; manual decision is a permissible policy, not a hardcoded lifecycle.

Publish supported capability/platform matrix and limits, not speculative guarantees. See [implementation sequence](../implementation-v0.1.md).
