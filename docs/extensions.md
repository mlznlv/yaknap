# Extension contracts

Status: proposed service provider interface (SPI). No third-party compatibility is claimed before implementation and contract testing.

## Extension points

| Port / capability | Responsibility |
| --- | --- |
| WorkSource | Discover and normalize work, revisions, dependencies and external intent |
| Identity / AuthorizationSource | Resolve stable identities; verify provenance, scope binding and revocation |
| AgentExecutor | Qualify and invoke an agent binding, observe outcomes and usage, optionally resume supported sessions |
| ExecutionEnvironment | Qualify isolation; prepare, start, observe, stop, fence and collect scoped jobs |
| StepHandler | Implement a typed operation with declared inputs, outcomes, resources and required capabilities |
| EffectGateway / adapter | Reconcile and request bounded authorized external operations with expected-state semantics |
| EvidenceVerifier | Validate typed evidence from qualified producers and applicable revisions |
| RunStore | Atomic claims, transitions, checkpoints, action intents and events |
| ArtifactStore | Immutable bounded artifacts, verified reads, access and retention |
| EventSink | Export committed events without authority to mutate scheduling state |

Code-host, CI, document publication or other domain-specific adapters implement relevant ports or capability contracts. They are not mandatory runtime dependencies. Use a compatible StepHandler for a new operation rather than changing the engine.

## Registration and compatibility

Use a typed registry constructed by the composition root. An installed extension declares a namespaced identifier, SPI version range, extension version, provided ports and step kinds, option schemas, typed outcomes, required permissions and capability probe. Reject duplicate identifiers and incompatible versions. Built-in extensions use exactly the same registry and contract tests.

Support explicit trusted registration and separately packaged extensions through Python packaging [entry points](https://packaging.python.org/en/latest/specifications/entry-points/). Discovery reads metadata before loading. Only operator-allowlisted packages with approved versions and integrity can execute. No task-controlled package installation, arbitrary module path, remote plugin download or dynamic execution of code in configuration.

Configuration selects an installed registered kind and supplies its options. Adding a compatible adapter or step handler requires no change or new release of core. A new engine primitive requires an explicit reviewed engine revision. The first release qualifies the extension boundary with an independently packaged test extension before claiming external extensibility.

## Trust boundary

Python extensions loaded in-process are trusted application code, not sandboxed. An extension manifest cannot grant itself access. Operator policy, qualified capabilities and the operating system enforce actual permissions. Untrusted workloads run outside the control-plane process with narrowly scoped I/O. Privileged effects are mediated by a separately authorized gateway; no agent or general step handler receives unrestricted publication, deployment or host authority.

## Contract tests

Every implementation supplies positive and negative fixtures for schema validation, identity/provenance, failure classification, timeouts, supported capabilities, revision applicability, cancellation, stale claim and ambiguous remote outcomes as applicable. A fake implementation and a second independent implementation pass the same contract suite without changing domain or workflow orchestration. A second implementation of one port does not establish compatibility of every integration.

Keep the extension SPI, persisted state schema, config schema and product version separately versioned. Document compatibility, deprecation and migrations; a new incompatible SPI requires an explicit version boundary and qualified upgrade. Do not claim a stable external API from a provisional design.

See [runtime design](design/runtime-v1.md) and [dependency policy](dependencies.md).
