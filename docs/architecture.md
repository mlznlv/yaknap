# Architecture

Status: proposed product architecture. Not an implemented runtime or compatibility claim.

## Context and scope

Yaknap is an orchestration kernel for authorized, bounded, agentic workflows. Clients, work sources, roles, workflow composition, execution environments, integrations and outcome types are configurable. Software development is a primary use case, not a required lifecycle. A workflow with no source repository or code host is valid when its required capabilities are supported and qualified.

Yaknap owns orchestration, state, resource coordination, configuration resolution, capability contracts, policy evaluation and evidence. Operators own infrastructure, trusted identities, credentials, deployment configuration and enabled workflows. Integrations translate external semantics at the boundary.

## Logical components

```mermaid
flowchart TB
    U["Operator / client"] --> A["Application boundary"]
    X["Work-source adapters"] --> A
    K["Trusted configuration"] --> P["Policy and capability resolution"]
    A --> P
    P --> S["Admission and scheduler"]
    S --> W["Workflow engine"]
    W <--> D["State and evidence ports"]
    W --> G["Capability gateway"]
    P --> G
    G --> R["Registered step handlers"]
    R --> E["Executor / environment adapters"]
    R --> H["External-effect adapters"]
    D --> V["Read-only projections / exporters"]
```

Modular monolith is the deployment baseline, not a single trust domain. Privileged effects, untrusted execution and independent verification have separately enforced identities and boundaries. A local deployment does not require network services between every module.

| Module | Owns | Must not own |
| --- | --- | --- |
| Domain | Work, scope, run, attempt, evidence, effect and transition semantics | Vendor payloads, I/O, project conventions |
| Configuration | Versioned schemas, resolution, provenance, references | Authority derived from candidate content |
| Policy | Authorization, constraints, effect/outcome predicates | Model-specific execution or workflow order |
| Admission | Eligibility, qualification, scope generation, revocation | External label vocabulary |
| Scheduler | Capacity, claims, waits, dependencies, fairness | Fixed role sequence or implementation semantics |
| Workflow engine | Traversal, typed outcomes, transitions, checkpoints | Provider selection logic or code-host lifecycle assumptions |
| Contracts | Typed ports, inputs, outputs, errors, versions | Concrete adapters or deployment setup |
| Extensions | Concrete source, executor, step, effect, store, exporter integrations | Core transitions or policy bypasses |
| Persistence | Transactional state and durable evidence | Workflow decisions |
| Operator interface | CLI/control requests and read-only projections | Direct unchecked mutation of state |

Dependencies point inward. Domain is I/O-free. Application modules depend on consumer-defined ports and versioned contracts. Concrete implementations are assembled at the composition root. Core never imports a vendor-specific extension. Delivery-specific types belong to the relevant capability, not generic workflow state.

## Extension model

[Extension contracts](extensions.md) define how an installed adapter or step kind is registered, resolved, version-checked and qualified. Built-in and separately packaged implementations use the same contract. Configuration selects registered instances; it cannot manufacture capabilities. Adding a compatible extension must not require editing core or adding provider-specific branches to scheduling.

A workflow is a versioned graph of supported steps, typed outcomes and bounded transitions. Role names are arbitrary user-defined identifiers. Policy attaches to actual operations and effects, not their labels or position in the graph.

## Invariants

- Persist intent before external effects, use stable identities and reconcile uncertainty; no exactly-once remote claim.
- Pin effective configuration, policy, workflow, trusted inputs and evidence provenance; current revocation and stricter restrictions still apply.
- Distinguish run state, external work intent, outcome type and historical events.
- Separate candidate mutation from independent evidence and privileged operations; a prompt or role name is not a security boundary.
- No environment-specific paths, provider/model names, labels, step sequences or operational limits in orchestration logic.
- Validate dependencies and extension compatibility; unsupported guarantees fail closed.

## Design documents

- [Runtime design](design/runtime-v1.md) — lifecycle, contracts, recovery, trust and acceptance.
- [Configuration](configuration.md) — user-facing composition.
- [Extensions](extensions.md) — registration and compatibility.
- [Deployment](deployment.md) — standalone distribution and operation.
- [Dependency policy](dependencies.md) — supported technology and release discipline.

All documents describe proposed behavior until qualification evidence exists. The [roadmap](roadmap.md) defines public milestones.
