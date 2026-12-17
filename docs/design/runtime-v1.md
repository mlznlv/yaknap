# Runtime design

Status: proposed architecture. Exact signatures, schemas and executable tests follow accepted vertical-slice specifications.

## Execution model

A single supervised coordinator initially interprets a finite sequential graph per run. Multiple execution scopes and shared capacity groups are represented from the beginning. Initially qualify serialized active steps and multiple parked runs; extend bounded concurrent dispatch and fairness before stable release. Parallel nodes within one run, nested graphs and distributed coordination are outside the first stable scope.

Use deterministic transition decisions over persisted facts; execute nondeterministic operations as bounded durable activities with recorded results. An interrupted activity may be attempted at least once; already committed results are not rerun. External operations require reconciliation rather than an exactly-once claim. See [ADR 0001](../adr/0001-durable-execution.md) for the provisional backend choice and required spike.

## Domain and work contract

| Entity | Contract |
| --- | --- |
| Scope / WorkRef | Stable internal identity, optional external adapter instance and immutable external identity |
| WorkSpec / Generation | Canonical material request, typed input, constraints and outcome contract |
| Authorization | Trusted principal, scope digest, applicable policy, revocation |
| WorkflowSnapshot | Resolved graph, bindings, policy and trusted content/contract versions |
| Run / Attempt | Stable IDs, state, node, claim fence, deadlines and recorded results |
| CapacityGroup | Operator-defined resource identity, availability and reservations |
| Evidence | Attributable typed predicate for exact input/output and policy/harness version |
| EffectIntent | Stable operation ID, target, request digest, expected state and reconciliation status |
| ArtifactRef | Immutable content digest, kind, bounded size and access scope |

Local submission, polling and event sources can implement the same work envelope. External status, priority, dependencies and lifecycle commands are optional mapped metadata. Neither repository nor tracker is required. Repeated discovery does not create duplicate generations. Scope changes invalidate authorization; source intent is distinct from runtime state. An outcome may be an artifact, decision or observed external result.

Define versioned canonical serialization with golden vectors; preserve significant text and absent/null/empty differences. Use SHA-256 with schema/domain separation and stable opaque IDs. Use UTC for persisted deadlines, monotonic clocks for process-local elapsed times. Do not serialize monotonic timestamps across restarts.

## Admission and policy

Authorize the exact material scope using trustworthy evidence; if event ordering or scope binding is insufficient, refuse dispatch or require a trusted explicit authorization. Revalidate qualification, current authority and revocation at dispatch, resume and effect admission. Configuration cannot manufacture authority.

Evaluate deterministic principal/action/resource/context decisions: default deny, explicit forbid overrides permit, require applicable approval and evidence as additional conditions. Bind approval to exact operation/outcome digest, actor, scope, policy and expiry/revocation. Routine effects already authorized by qualified policy need no repeated human decision. Changed inputs invalidate applicable authorization/evidence. See [security design](security.md).

## Workflow semantics

A graph has arbitrary node IDs, registered operations, typed input/output references, finite time/resource bounds and typed transitions. Initial primitives: invoke operation, evaluate evidence, await condition, accept/fail outcome. Domain behavior resides in handlers. No arbitrary executable expressions.

Compile before activation: resolve references, validate declared outcome variants and exhaustive or fail-closed transitions, input/output compatibility, reachability and bounded cycles. In the initial engine each business result selects at most one edge. Runtime waits, retries, blocks and cancellations are engine classifications. Persist aggregate budgets and loop counters; transitions and restart cannot reset them.

Every attempt binds immutable inputs, implementation version, output schema, artifact refs and classification. Commit accepted output, provenance and next node atomically. A verifier invocation succeeding does not mean its verdict passed. Invalidate dependent evidence when inputs change. Terminal acceptance resolves explicit evidence against current outcome. A remote delivery is accepted only when observed.

## State and scheduling

| State | Meaning |
| --- | --- |
| READY | Admitted and eligible |
| RUNNING | Fenced claim executing or collecting a step |
| WAITING | Nonterminal wait with reason and deadline |
| HELD | Reversibly paused; no new dispatch or effects |
| BLOCKED | No safe automatic continuation |
| DONE | Accepted terminal outcome |
| FAILED | Irrecoverable failure or exhausted finite budget |
| CANCELLED | Terminal cancellation; uncertain effects still reconcile |

Define the complete transition table before code. READY → RUNNING atomically claims and reserves. RUNNING → READY/WAITING requires recorded result/checkpoint and release or quarantine of prior job. WAITING → READY requires current eligibility and recovery. HELD resumes only with current valid authority; BLOCKED requires authorized resolution. Terminal states do not dispatch. Outstanding effect reconciliation is separate from run status.

On each reconciliation tick: recover uncertain actions/jobs, refresh authority, resolve waits and external outcomes, select eligible work, atomically reserve capacity/claim, record launch intent, dispatch and commit results/events. Failed authority refresh prevents sensitive work. Bound queue and outstanding work, capacity across scope/environment/shared accounts, deadlines and retry budgets. Release actual slots only after confirmed completion or termination. A blocked binding must not prevent unrelated eligible work from using capacity. Deterministic tie-break and configurable fairness/aging; qualify starvation bounds before concurrent scheduling claim.

Separate transient retries, engineering repairs, quota/auth waits and aggregate invocation/time/resource budgets. Honor supported reset/Retry-After signals; otherwise bounded backoff with jitter and deadline. Unknown usage is not zero. Stop applies during waits; no unapproved fallback or spending. Unknown cost cannot satisfy a known hard ceiling.

## Durable state and effects

Internal RunStore operations are transactional, not generic CRUD: claim/reservation, fenced transition/output/evidence/intent/event and release use compare-and-set preconditions. No DB transaction spans an external call. Single coordinator writer with protected service lock and monotonically increasing durable epoch; workers return structured results. Replacement internal backend must prove equivalent uniqueness, durability and fencing.

Persist intent before process launch or external mutation: stable ID, target scope, operation version, canonical request digest, expected state, attempt/fence. Same key with different content conflicts. Track pending, in-flight, confirmed, rejected and unknown outcomes. Retry uncertain effect only after proven absence or a qualified idempotent retry contract, with current authority/bounds; an eventually consistent not-found is insufficient. Reconcile accepted effects even after cancellation. No implicit compensation.

Allocate durable job identity before launch. Collect matching job/attempt/fence results; expiry alone is not termination. Confirm stop and fence workspace/authority or quarantine before replacing a stale writer. Gateway checks epoch and fence; remote conditional updates or equivalent serialization must be qualified. Disable automatic effects where required target guarantees cannot be enforced. Revocation can race with a remote accepted operation; reconcile rather than promise atomic remote revocation.

Persist immutable bounded artifacts before referencing them. Reconcile orphans under retention. Checkpoint partial outputs, trusted input and opaque session refs where supported; resume only compatible task/role/account/workspace sessions. Otherwise use safe checkpoint with new bounded invocation. Replaying a step is not resuming a provider session.

Test crash windows before launch/send, after launch/send before response, and after response before commit. Stop new effects on state write failure. Consistent backup, restoration and compatible schema migration are required; reconcile remote effects before rollback.

## Observation and control

Commit append-only audit events and outbox with state changes. Stable IDs, schema version, timestamp, scope/run/attempt, producer, transition/reason, actual duration, contract revision and safe artifact references. Export at least once with deduplication; exporter outage does not undo committed state. Bound backlog and stop dispatch before losing required audit evidence. Separate current-state snapshots from historical events.

Use [CloudEvents](https://cloudevents.io/) as an export envelope and [OpenTelemetry](https://opentelemetry.io/docs/specs/otel/) for optional telemetry. Trace per run, spans per step/attempt, bounded metric cardinality; pin any experimental GenAI semantic conventions per exporter. Record actual reported executor/model/options/version and usage (nullable), queue/active/wait durations, findings and outcomes. Redact before storage/export; no raw prompts, credentials, private reasoning or unrestricted transcripts. Telemetry never grants mutation authority.

Provide inactive initialization, config validation/explanation, qualification diagnostics, supervised execution, status, inspection and authorized hold/resume/cancel. Mutations use audited coordinator requests or exclusive offline operations.

## Acceptance

See [verification scenarios](verification.md) and [roadmap](../roadmap.md). First prove a thin authorized real workflow with a verified outcome/effect; then qualify recovery, alternate workflows, new roles, independent extension, concurrent scopes, automatic effects and release lifecycle incrementally. Each supported capability has contract and observed platform evidence. No arbitrary graph execution or universal integration claim.
