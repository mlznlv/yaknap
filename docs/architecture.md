# Architecture

Status: proposed design; implementation and qualification pending.

Yaknap is a modular runtime for configurable engineering workflows. Work sources, execution environments, agent bindings, tools, step composition and result types are independent choices. No repository, issue tracker, provider, development methodology, model or role is mandatory.

## Structure

```mermaid
flowchart TB
    C["Configuration and operator policy"] --> A["Admission"]
    S["Work sources"] --> A
    A --> Q["Scheduler"]
    Q --> W["Workflow engine"]
    W <--> D["Durable state"]
    W --> H["Registered step capabilities"]
    H --> G["Authorized capability gateways"]
    G --> E["Execution environments"]
    G --> X["External-effect adapters"]
    W --> O["Evidence and audit"]
    D --> V["Read-only projections"]
```

| Module | Responsibility |
| --- | --- |
| Domain | Work, scope, run, attempt, outcome, effect and evidence semantics |
| Configuration | Versioned schemas, resolution, provenance, references |
| Policy / admission | Authorization, constraints, qualification and revocation |
| Scheduler | Eligibility, capacity, claims, waits and fairness |
| Engine | Graph traversal, typed outcomes, transitions and checkpoints |
| Contracts | Narrow typed interfaces and extension versioning |
| Adapters | Concrete source, executor, step and effect implementations |
| Persistence | Transactional state, durable artifacts and audit |
| Operator interface | Authorized control requests and read-only views |

## Dependency direction

A modular monolith is the deployment baseline, not a single security domain. Domain has no I/O. Application depends on domain and contracts; adapters depend on the public SPI, not application internals. Only the composition root imports concrete implementations. Enforce an acyclic import graph and one owner per state transition in CI. No vendor types, provider-specific conditions, fixed role names, label literals or deployment paths in core.

Handlers receive bounded immutable inputs and scoped ports; they return typed results or requests. The engine alone commits transitions. Privileged gateways authorize effects independently. Internal storage and telemetry contracts are replaceable implementation boundaries, not promises of a stable third-party SPI.

Compatible extension implementations must not require changing core. Establish contracts on a walking skeleton, then validate them with a second materially different implementation. Generalize only on evidence; no mandatory plugin ecosystem or speculative abstraction. See [extensions](extensions.md).

## Trust boundaries

```mermaid
flowchart LR
    O["Trusted operator"] --> C["Coordinator / service identity"]
    C -->|scoped job| W["Isolated workload / worker identity"]
    W -->|bounded output| C
    C -->|immutable input| V["Independent verifier identity"]
    V -->|attested evidence| C
    C -->|typed authorized request| G["Effect gateway / separate identity"]
    G --> T["External target"]
    C --> D["Protected state and audit"]
```

Worker and verifier cannot mutate coordinator state or policy. Verifier cannot mutate the candidate. Gateway owns narrowly scoped effect credentials; neither coordinator nor workload receives them. A gateway is a separate process/OS identity, not merely a module. Approved in-process plugins are trusted control-plane code; they do not establish isolation. Deployment must qualify actual isolation, credentials and IPC boundaries.

## Invariants

Normative MUST and MUST NOT have their ordinary requirements meaning; SHOULD permits a documented justified exception.

| ID | Requirement |
| --- | --- |
| INV-CONFIG | Runs MUST bind validated configuration, contract and instruction versions; stricter current policy and revocation still apply. |
| INV-AUTH | Dispatch and privileged effects MUST have current scope-bound authority; configuration or role names MUST NOT grant it. |
| INV-STATE | Transitions MUST be atomic, fenced and tied to observed results. |
| INV-EFFECT | External intent MUST be durable before mutation; unknown results MUST be reconciled, not blindly retried. |
| INV-EVIDENCE | Required evidence MUST be attributable to an authorized producer, applicable to exact inputs/outcomes, and independent where required. |
| INV-BOUND | Execution MUST respect finite resource and time ceilings, including across restart. |
| INV-EXT | Unsupported contracts or capability guarantees MUST fail closed. |
| INV-AUDIT | Required audit evidence MUST survive workspace disposal and restart. |

## Design references

- [Runtime design](design/runtime-v1.md) — state, graph and effect contracts.
- [Configuration](configuration.md) and [extensions](extensions.md) — composition and SPI.
- [Security design](design/security.md) — threat model and evidence.
- [Decisions](adr/README.md) — architecture decision records.
- [Dependency policy](dependencies.md) and [deployment](deployment.md).
- [Roadmap](roadmap.md) — finite release objectives.

No capability is supported until implementation and qualification evidence exists.
