# Work management

Status: proposed integration contract. Labels and automation are not provisioned by this document.

GitHub is the initial work-tracker adapter. Labels express intent and policy; the runtime owns current execution state. An issue may be created by anyone, but only a verified trusted authorization event on the approved issue revision permits agent execution.

## Example GitHub label preset

The vocabulary below is an initial configurable mapping, not a required naming convention. Other projects may choose different labels or tracker fields. Core policy operates on normalized semantics rather than external label literals.

| Label | Meaning |
| --- | --- |
| `agent:run` | Explicit execution authorization by a trusted identity |
| `agent:hold` | Hold or cancel at a safe gate |
| `priority:p0` | Critical |
| `priority:p1` | High |
| `priority:p2` | Normal (default) |
| `priority:p3` | Low |
| `risk:low` | Candidate for fast workflow |
| `risk:medium` | Standard workflow |
| `risk:high` | Extended verification and mandatory gates where applicable |
| `approval:required` | Owner must approve the exact PR revision |
| `type:feature` | New behavior |
| `type:bug` | Defect |
| `type:refactoring` | Internal restructuring |
| `type:research` | Investigation |
| `type:maintenance` | Maintenance |

Priority and risk are independent; each has one effective value. Missing or conflicting policy information is resolved conservatively. A label cannot override mandatory risk or security checks. External events, issue text, comments and PRs are untrusted data and never themselves grant execution authority.

## Example software-delivery lifecycle

This lifecycle illustrates a delivery workflow; configured roles, step order and artifact outcomes may differ. The runtime owns execution state regardless of workflow.

Backlog → ready → queued → planning (when needed) → implementing → testing → reviewing → ready to merge → done.

Additional states include waiting for quota, dependency, authentication or approval; repair required; blocked; failed; cancelled. Readiness is derived from project qualification, approved scope, trusted authorization, dependencies and stop controls. Do not manage these states as an independent manual label queue.

## Delivery policy

The default pilot uses manual merge. After project policy is qualified and explicitly enabled, ordinary verified PRs merge automatically. A trusted approval requirement or a mandatory policy gate requires owner approval on the exact candidate. Re-evaluate authorization, review evidence, current SHA, required checks and branch rules before merging. Changes to sensitive policy or active deployment need separate authorization.

Public contributions are welcome. They do not automatically consume a maintainer's agent budget.
