# Work management

Status: proposed normalized work contract. No tracker or label vocabulary is required by Yaknap.

## Intent and authority

A work source provides work identity, material scope, dependencies, priority and external intent. Adapters normalize fields, statuses, events or labels into typed concepts. The runtime owns execution state; the source owns work intent. External submissions and candidate content are untrusted. Only verified trusted authorization of the current scope generation permits dispatch. A label, status change, role name or comment alone cannot grant authority.

| Concept | Meaning |
| --- | --- |
| Work identity and generation | Stable external reference and approved material scope |
| Authorization | Trusted actor/event and scope-bound authority; revocable |
| Priority | Operator-configured scheduling order, never permission |
| Risk / requirements | Policy-relevant constraints and required evidence |
| Hold / cancellation | Stop new work and effects at safe boundaries |
| Dependencies | Eligibility constraints resolved by qualified source and policy |
| Approval | Trusted decision on a specific effect/outcome revision |

Operators may map these concepts to any supported tracker representation. Conflicting or missing authority is rejected; priority and labels cannot lower mandatory constraints. External representation does not become core state.

## Runtime lifecycle

A run progresses through eligible, running, waiting, blocked or terminal states. The current workflow node, attempt, wait reason, resource reservations and outcome/effect status are separate dimensions. Hold is reversible only within current authorization; cancellation terminates the generation and reconciles outstanding effects. A terminal generation cannot be implicitly replayed.

Workflows define supported step order and result types. No fixed SDLC stages, PR lifecycle or operator review for every run. A configured effect may require independent evidence or a trusted approval bound to the exact candidate/outcome; privileged effects always require current policy authorization. Failed or ambiguous evidence cannot be treated as success. An accepted external effect is reconciled, not undone by a local cancel.

See [configuration](configuration.md) and [runtime design](design/runtime-v1.md).
