# Implementation sequence

Status: proposed public engineering slices. Detailed interfaces, acceptance tests and commands follow design review. This is not an authorized issue queue.

| Slice | Dependencies | Observable result |
| --- | --- | --- |
| Package | Accepted design | Locked build/runtime/dev tools, installable wheel, inactive CLI, import-boundary checks |
| Contracts | Package | Typed domain values, versioned SPI, registry, strict config and provenance; negative config tests |
| State | Contracts | Atomic claims, transitions, artifacts, effect intent and events; crash and stale-writer tests |
| Engine | State | Bounded graph and typed outcomes, configurable scheduling and waits; fake capability fixtures |
| Admission | Contracts, State | Qualified work/identity adapters and current scope authorization; untrusted input rejected |
| Execution | Contracts, State, Admission | Isolated job execution, configured arbitrary roles and structured results; negative privilege and wait tests |
| Extension proof | Contracts, Engine | Separately packaged test capability loaded from approved entry point without core modification; compatibility rejection tests |
| Evidence and effects | Engine, Admission, Execution | Typed evidence gates, scoped effect gateway, remote reconciliation; stale evidence and duplicate-effect tests |
| Operator interface | Engine, Evidence and effects | Validation, diagnostics, status, stop/resume, event export and durable artifacts |
| Release qualification | All previous slices | Clean supported-platform install, two distinct workflows, config-only role addition, extension proof, restart/restore and documented limits |

Extend concurrent multi-project scheduling, richer graphs and additional integrations through qualified slices. Keep foundational invariants in the first release. No fixed provider, role, source, effect or outcome is a prerequisite for the generic engine. The concrete reference adapters are chosen according to supported capabilities and reviewed compatibility evidence.

Each slice defines its consumed and produced interfaces, exact paths, tests, failure cases and acceptance evidence before implementation. Verify dependencies, state/config/SPI compatibility and release reproducibility using [dependency policy](dependencies.md). Use a method appropriate to change size; no personal toolchain or development methodology is required.
