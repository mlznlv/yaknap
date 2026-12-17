# Extension contracts

Status: proposed SPI; compatibility is established by implementation and qualification.

## Public extension points

| Contract | Responsibility |
| --- | --- |
| WorkSource | Submit/discover and normalize work and optional external intent |
| AgentExecutor | Invoke an authorized binding, return structured outcomes and supported session recovery |
| ExecutionEnvironment | Prepare, start, observe, stop, fence and collect scoped jobs |
| StepHandler | Typed operation with declared inputs, results and required capabilities |
| EffectAdapter | Reconcile and request bounded authorized external operations with expected-state semantics |

Identity verification and evidence collection have typed internal boundaries and qualified adapters; their public extension surfaces follow demonstrated need. RunStore, ArtifactStore and EventSink are internal ports in the first release. No external storage backend compatibility promise. Integrations such as source control or external publication belong to relevant capabilities, not generic state.

## Registration

Separate registered kinds (code and schemas) from configured instances (options, identity and limits). A kind declares namespace, SPI version range, supported contract versions and permissions. Multiple instances are valid. Effective capabilities intersect declared, operator-granted and observed capabilities.

Use a composition-root registry and [Python entry points](https://packaging.python.org/en/latest/specifications/entry-points/) for separately packaged implementations once qualified. Discover metadata before import; verify approved package identity, version and integrity against the installed manifest. Reject duplicate or incompatible kinds before load. Validate descriptors, probe under intended identities, activate atomically. No task-controlled installation, candidate import paths or executable configuration.

A handler receives an immutable typed input envelope and returns bounded typed business results, artifact references and permitted effect requests. Core validates schema and provenance, commits transitions and applies normalized runtime classifications. Handlers cannot write core state or choose arbitrary next nodes.

## Trust and evolution

In-process extensions are trusted application code, not sandboxed. Untrusted extension code is outside the first-release scope. The coordinator lacks ambient privileged effect credentials; a separate gateway process/identity independently checks authority, target, fencing and evidence. Candidate execution uses qualified external isolation. No manifest grants permissions.

Pin implementation version and contract digest per run. Do not hot-swap active implementations. Drain or checkpoint and reconcile before activation of a new version; incompatible active runs require explicit migration or remain blocked.

Start with narrow contracts used by one real vertical path. Validate a second implementation before generalizing the relevant contract; use a third case before adding broad abstractions. Built-in and separately packaged implementations use the same test suite. Prove an independently installed extension with an unchanged core wheel before claiming external extensibility.

Contract suites include invalid options/output, duplicate kind, unapproved package rejection before import, timeout, cancellation, stale claim and ambiguous effects where applicable. Product, SPI, config, persisted state and event schema versions are separate. See [runtime design](design/runtime-v1.md) and [security design](design/security.md).
