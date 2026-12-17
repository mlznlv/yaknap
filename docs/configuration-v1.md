# Configuration v1

**Status:** proposed interface, not a runnable schema. See [runtime design](superpowers/specs/2026-12-17-runtime-v0.1-design.md).

## Resolution and trust

Product defaults → trusted deployment registry → qualified project selection → allowed task overrides. Operator policy is an independent restriction envelope: intersect permissions and ceilings, never replace them through an override. Merge named maps by declared key and per-field rule; scalars replace only when permitted; lists replace as a unit unless an explicit schema rule says otherwise. Unknown and duplicate keys, unsafe YAML tags/aliases, excessive nesting/size and conflicting mappings fail validation. No arbitrary shell/eval templates. Paths are resolved under allowed roots. Secret references resolve only in a trusted process. Provider-specific options are validated by that adapter.

Pin effective configuration, workflow revision, policy and instruction/skill digests to admitted run. Record field provenance and sanitized digest. Invalid activation retains last valid state; relevant changes require qualification, and changed scope or evidence requires renewed authorization/verification. Current stricter policy and stop/revocation continue to apply. A config change cannot manufacture a new capability or privilege.

## Named objects

| Object | Purpose |
| --- | --- |
| Adapter instance | Registered kind, endpoint/implementation, credential reference, capability qualification |
| Account | Opaque capacity group, permitted models and limits |
| Role | Arbitrary name, trusted instructions/skills, tool requirements, output contract |
| Agent | Binding of role, executor, model, account and execution policy |
| Command | Trusted argv vector, environment profile, timeout, allowed input/output scope |
| Workflow | Versioned graph of supported step invocations, typed transitions and bounds |
| Project | Stable ID, independently selected integrations, external mappings, workflow and policy |
| Operator policy | Trusted identities, permissions, hard ceilings, protected surfaces and mandatory evidence for effects |

The following partial examples communicate the intended interface, not finalized keys or executable configuration. I02 will establish the actual schema, complete working presets and fixtures.

```yaml
schema_version: 1

executors:
  authoring:
    kind: claude-code
    account_ref: author-account
  auditing:
    kind: codex-cli
    account_ref: review-account

roles:
  implement:
    instructions_ref: instructions/implement.md
    skills: [test-driven-development]
    output_contract: candidate-outcome-v1
  inspect:
    instructions_ref: instructions/inspect.md
    skills: []
    output_contract: review-verdict-v1
  investigate:
    instructions_ref: instructions/investigate.md
    skills: []
    output_contract: findings-v1

agents:
  primary:
    role: implement
    executor: authoring
    model: sonnet
    execution_policy: candidate-write
  independent:
    role: inspect
    executor: auditing
    model: configured-model
    reasoning_effort: medium
    execution_policy: independent-read
  discovery:
    role: investigate
    executor: authoring
    model: haiku
    execution_policy: task-read

projects:
  example:
    enabled: false
    tracker_ref: example-tracker
    identity_ref: example-identity
    code_host_ref: example-host
    ci_ref: example-ci
    base_branch: main
    mappings:
      authorize: "agent:run"
      hold: "agent:hold"
      require_approval: "approval:required"
      priorities:
        "priority:p0": 0
        "priority:p1": 10
        "priority:p2": 20
        "priority:p3": 30
    workflow_ref: review-first
    delivery_mode: manual
```

## Workflow composition

```mermaid
flowchart LR
    A["Configured implementation binding"] --> B["Test capability"]
    B --> C["Independent review capability"]
    C --> D["Scoped publication capability"]
    D --> E["CI evidence"]
    E --> F["Review-ready outcome"]
    B -->|repairable failure| A
    C -->|changes required| A
    E -->|repairable failure| A
```

This is one software-delivery preset, not a mandatory lifecycle. A graph may instead invoke research and evidence-assessment bindings and terminate with a verified report. Every node has its own arbitrary ID, registered step kind, input/output contracts, reference, timeout and typed outcome transitions. Bounded repair edges use configured budgets. The runtime validates graph paths and actual evidence at effect boundaries. A graph cannot grant permissions or remove mandatory policy. No implicit requirement for all workflows to have a developer, reviewer or PR.

Acceptance: change mappings, model/effort, role names and supported graph composition without editing core. Add an arbitrary new role and run it using the same installed release. Reject duplicate keys, unknown refs, unsupported capabilities, unbounded loops, ambiguous mapping and attempts to bypass operator ceilings or effect evidence. Verify pinned digest and provenance after restart. Prove role renaming cannot satisfy an independent evidence gate.
