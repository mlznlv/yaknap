# Implementation approach

Status: proposed vertical slices; the [roadmap](roadmap.md) owns release objectives. Issues own execution status.

Build a walking skeleton before broad abstractions. Reuse existing code only when licensing, provenance and regression evidence justify it. No requirement to use a particular existing implementation or deployment.

| Slice | Depends on | Demonstrable result |
| --- | --- | --- |
| A — Walking skeleton | Accepted design | Installable wheel, one authorized real input → bounded agent operation → verified outcome → scoped observable effect; inactive by default |
| B — Durable execution decision | A | Compare baseline and embedded engine using identical fault fixtures; record actual decision, versions and maintenance evidence |
| C — Recoverable execution | B | Checkpoint, durable waits, current authority, effect reconciliation and restore on the same real path |
| D — Composition proof | C | New role and materially different workflow, including source-free execution, with unchanged core; typed graph and config tests |
| E — Extension proof | D | Second implementation of a used contract and separately packaged extension; incompatible/unapproved extension rejected |
| F — Scheduling and delivery | C–E | Independent capacity groups, bounded concurrent scopes, fairness and qualified policy-controlled effects with optional approval |
| G — Operational release | F | Supported install, observability, upgrade/rollback, published capability matrix and negative acceptance suite |

Introduce only the contracts needed by each path. The second use case tests the abstraction; generalize after concrete evidence. Each slice produces a reviewed specification, exact acceptance tests, actual results and independently reviewable changes. Use [verification scenarios](design/verification.md). Choose contributor tooling independently of the product. No private operating plan or fixed SDLC is part of the public interface.
