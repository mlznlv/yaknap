# Configuration

Status: proposed versioned interface. Examples illustrate the design; they are not executable configuration or supported integrations.

## Model

Operators configure the system outside installed package and candidate workspaces. Configuration is declarative, validated and auditable.

| Object | Purpose |
| --- | --- |
| Adapter instance | Registered extension kind, compatible options and scoped credential references |
| Capacity group | Shared authorized resource identity, capacity and cooldown policy |
| Role | Arbitrary identifier, instructions, skill references, required tool capabilities and output contract |
| Agent binding | Role, executor instance, model/options, capacity group and execution policy |
| Step binding | Registered step kind, typed inputs/outputs, permitted operations and bounds |
| Workflow | Versioned graph of steps, transitions, deadlines and outcome contracts |
| Project | Stable ID, enabled state, work source, workflow selection, optional workspace/integration bindings |
| Operator policy | Trusted identities, permissions, hard resource ceilings, mandatory evidence and effect constraints |
| Store / exporter | Configured state, artifact and observation backend instances |

A project is an administrative execution scope, not necessarily a repository. A role is not a subclass, enum, identity or authority grant. A model is an executor option, not core behavior. Workflows may use no agent step or no source host when appropriate.

## Resolution

Resolve documented product defaults, trusted deployment configuration, qualified project selection and explicitly allowed task overrides. Operator policy is an independent restriction envelope. Intersect permissions, allowed capabilities and ceilings; never let a later layer overwrite a trusted floor.

Named maps merge by declared key and field rule; lists replace as a unit unless a documented schema rule says otherwise. Unknown and duplicate keys, unsafe YAML tags/aliases, invalid scalars, excessive input and conflicting mappings fail validation. No arbitrary executable config, dynamic import path from work input or unbounded expression language. Paths resolve beneath allowed roots. Credential references resolve only in a trusted process. Adapters validate their own typed options.

Each admitted run pins effective configuration, workflow revision, policy and trusted instruction/skill digests. Record sanitized provenance. Config changes are atomic; invalid activation keeps the last valid configuration. Relevant changes require qualification. Current stop, revocation and stricter restrictions still apply to dispatch and effects.

## Illustrative composition

Identifiers below are fictional; no provider, model, tracker or environment is required.

```yaml
schema_version: 1

roles:
  analyze:
    instructions_ref: instructions/analyze.md
    skills: []
    output_contract: findings-v1
  assess:
    instructions_ref: instructions/assess.md
    output_contract: assessment-v1

agents:
  primary:
    role_ref: analyze
    executor_ref: configured-executor
    model_ref: configured-model
    execution_policy_ref: task-scope
  independent:
    role_ref: assess
    executor_ref: configured-verifier
    execution_policy_ref: evidence-read

workflows:
  evaluate:
    version: 1
    entry: inspect
    steps:
      inspect:
        kind: agent.invoke
        binding_ref: primary
        transitions:
          success: validate
          failure: stop
      validate:
        kind: agent.invoke
        binding_ref: independent
        transitions:
          success: finish
          failure: stop
      finish:
        kind: outcome.accept
        contract_ref: verified-artifact-v1
      stop:
        kind: outcome.fail

projects:
  example:
    enabled: false
    work_source_ref: configured-source
    workflow_ref: evaluate
```

This partial illustration omits registry, bounds, typed evidence mappings and operator policy. The schema and runnable examples must be published with implementation. Another workflow could perform a deterministic transformation, use a code verification capability, or request a policy-authorized external effect.

## Qualification

Validate names, schema versions, references, required inputs, supported outcomes, bounded loops, reachable terminal outcomes, resource limits and actual capability compatibility. Configuration selects a qualified supported graph, not an unknown implementation.

Prove the same installed runtime can run materially different workflows, add an arbitrary role, change bindings and external field mappings and select another registered implementation without source changes. Reject unsafe config, unsupported capabilities, ambiguous mappings, unbounded loops and attempted policy weakening. A new role name cannot satisfy an independent evidence requirement without trusted provenance.

See [architecture](architecture.md), [extensions](extensions.md) and [deployment](deployment.md).
