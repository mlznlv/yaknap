# Configuration

Status: proposed versioned interface. Examples are illustrative, not runnable.

## Configuration model

| Object | Purpose |
| --- | --- |
| Extension instance | Registered kind, validated options, scoped credential references |
| Capacity group | Shared resource identity, concurrency, cooldown and budget |
| Role | Arbitrary identifier, instructions, skill references and output contract |
| Agent binding | Role, executor, model/options, permitted tools and execution policy |
| Workflow | Versioned graph of registered steps, data bindings, transitions and bounds |
| Scope | Optional named project or execution context, integration selections and limits |
| Routing | Deterministic eligible-binding and workflow selection rules |
| Operator policy | Trusted identities, permissions, hard ceilings and evidence requirements |

A scope is not necessarily a repository. A role is not a class, enum or authorization. A workflow may omit agents or source-control integrations.

## Resolution and validation

Use TOML 1.0 through standard-library tomllib initially; JSON is an interchange format. Avoid ambiguous scalar coercion and executable configuration. Generate JSON Schema 2020-12 from strict typed boundary models for editor and CI validation. Schema validation is followed by reference, graph, capability and policy checks.

Compose named objects by explicit reference. Product defaults supply omitted fields; trusted deployment defines instances; scope selects approved instances and explicitly overridable fields; task inputs may override only declared parameters. No implicit recursive merge. Lists replace as a unit at a declared override point. Unknown fields, duplicate definitions, incompatible schemas and conflicting references fail validation. Trusted policy is an independent restriction envelope, not another override layer.

Provide validation and a redacted effective-config explanation with field provenance and change preview. Pin resolved graph, extension versions, instructions/skill content digests and evidence contracts at admission. Record secret references, not values. Reload is atomic; invalid changes retain last valid configuration. Changes that alter authority or qualification require requalification. Current revocation and stricter limits still apply.

Routing is declarative and deterministic using required capabilities, available capacity and policy predicates. Record actual binding per attempt. Fallback must preserve the contract, authority and budgets. No automatic quota circumvention or unapproved spending. If nothing qualifies, wait or block.

## Example

```toml
schema_version = 1

[roles.analyze]
instructions_ref = "instructions/analyze.md"
output_contract = "findings.v1"

[agents.primary]
role_ref = "analyze"
executor_ref = "configured-executor"
model_ref = "configured-model"

[workflows.assess]
entry = "inspect"
outcome_contract = "assessment.v1"

[workflows.assess.steps.inspect]
kind = "agent.invoke"
binding_ref = "primary"
transitions = { produced = "finish", invalid = "stop" }

[workflows.assess.steps.finish]
kind = "outcome.accept"

[workflows.assess.steps.stop]
kind = "outcome.fail"
```

This fragment omits required registered instances, typed data bindings, limits and policy. Real examples accompany the released schema. Step contracts declare a closed set of business outcomes; transitions must be exhaustive or have an explicit fail-closed default. Runtime retry/wait/block/cancel/unknown classifications are not business outcomes. No arbitrary next-node selection by model output.

Control flow and payload bindings are distinct. Steps consume immutable request/config inputs and explicitly selected accepted upstream outputs. Changes invalidate dependent evidence. Bound total execution time, invocation count, resource use, loops and waits; restart cannot reset a budget.

Acceptance: with an unchanged installed runtime, add a new role, select different supported bindings and run a materially different graph. Reject unknown capabilities, invalid transitions, unauthorized overrides and attempts to weaken policy. See [runtime design](design/runtime-v1.md).
