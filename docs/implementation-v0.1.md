# v0.1 implementation sequence

**Status:** proposed dependency graph, not executable per-file plans or an authorized backlog. See the [runtime design](superpowers/specs/2026-12-17-runtime-v0.1-design.md). After design approval, each slice gets a bounded Superpowers implementation plan with exact interfaces, paths, failing tests, expected commands and independent review. Public tasks do not need access to private deployment repositories.

| Slice | Dependencies | Deliverable and independent acceptance |
| --- | --- | --- |
| D01 | Design review | Accepted runtime/config/trust contracts; decide storage and precise first-release guarantees. |
| D02 | D01 | Reviewed sanitized extraction manifest and behavior characterization, source license/provenance and privacy review; public work graph. |
| I01 | D02 | Wheel + CLI foundation, pinned tooling and CI. Clean install on supported Linux, inactive by default. |
| I02 | I01 | Domain types, strict config and registered ports; arbitrary roles, label mapping, graph validation and operator floors. Negative config fixtures and config-only role proof. |
| I03 | I02 | Durable state, artifact and effect intent; stable claim, transaction and event. Crash/restart, stale writer, write failure, ambiguous effect tests. |
| I04 | I02, I03 | Trusted admission, qualification and initial GitHub adapters. Scope change/public issue/unknown actor produce no agent dispatch. Contract tests and actual capability probes. |
| I05 | I02, I03 | Execution gateway, configured executor adapters, role isolation, bounded results, supported auth and wait classification. Negative privilege and missing-outcome tests. |
| I06 | I03–I05 | Finite configurable graph, deterministic/independent evidence and scoped publication. Fake adapters first, exact-revision proof, bounded repair and one PR under reconciliation tests. Demonstrate graph without code delivery capability. |
| I07 | I06 | Operator status/inspect/doctor, safe stop, committed event export and durable artifacts; checkpoint recovery. Verify current state vs history. |
| I08 | I01–I07 | Release candidate wheel, schema/presets, installation/recovery guide, clean Linux qualification with real authorized work and offline clients. |
| M01 | I08 | Consumer deployment canary: inactive install, state reconciliation, scoped enablement, rollback rehearsal and one scheduler. |
| F01 | M01 | Dogfood a low-risk Yaknap change using pinned qualified installed release; successor build and separate activation. |
| F02 | F01 | Extend supported recovery, scheduler, workflows, independent acceptance, deterministic merge, observability and second adapter; qualify ten representative tasks across two projects. |

Core config/authorization/evidence invariants are not deferred. Pilot/manual merge and bounded sequential execution are intentional limits. All steps use the established repository engineering contract; no source work before accepted scope or publication before approved extraction.

## Requirement traceability

These are planned coverage groups, not completion claims. The detailed product baseline is maintained by the maintainer; these public IDs support issue traceability without publishing private operating details. Each implementation issue must carry its specific requirement IDs and acceptance evidence. Deferred capability slices must become explicit issues before declaring broader product readiness.

| Requirements | Slices | Later qualification |
| --- | --- | --- |
| PX-01–PX-06 | D01–D02, I04, I07–I08 | Planning/onboarding automation, F02 |
| CF-01–CF-08 | I02, I04–I06 | Second adapter and additional step capabilities, F02 |
| WK-01–WK-07 | I04, I06, I07 | Global multi-project scheduling, F02 |
| DV-01–DV-11 | I05–I06, I08 | Risk paths, independent acceptance, artifact outcomes, deterministic merge, F02 |
| AG-01–AG-09 | I02, I05–I07 | Full supported session resume and advanced routing, F02 |
| DR-01–DR-06 | I03, I05–I07, M01 | Broader recovery and concurrency, F02 |
| SE-01–SE-08 | D02, I04–I06, M01, F01 | Full policy/merge and multi-project negative tests, F02 |
| OB-01–OB-06 | I03, I07–I08 | Complete operator dashboards/metrics and observed outcomes, F02 |
| AR-01–AR-07 | D01–D02, I01–I08 | Portability and second real adapter, F02 |
| DP-01–DP-05 | I01, I08, M01, F01 | External installation and tested upgrades/rollback |

Review focus: prevent duplicate external publication on timeout; reject public input and changed approved scope; block candidate-controlled review/evidence; release quota waits while respecting hold and current authority; fence stale workers during restart and cutover. Each exact slice plan must add the corresponding negative test before code. The program plan does not invent code signatures before approved design.

## Release boundaries

The initial canary is manual delivery and limited scope. Source merge is not deployment authority. A qualified installed release may develop later code, but installation, migration and rollback remain separate decisions. A verified PR is not proof of integrated delivery. No claim of full product maturity, arbitrary graph execution or broad portability from v0.1.
