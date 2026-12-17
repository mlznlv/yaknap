# Architecture constraints

- Core owns generic domain semantics, orchestration, state and policy. Dependencies point inward through typed ports; concrete adapters and step capabilities are composed at the boundary.
- Configuration owns project identities, provider/model selections, role identifiers, workflow composition, mappings, paths and operational settings. No deployment-specific or provider-specific conditions in core.
- Use explicit versioned contracts, capability qualification and independently testable modules. A compatible new adapter or step kind must not require changes to the scheduler or workflow engine.
- Persist intent before external effects, reconcile uncertain outcomes, fence stale writers and pin evidence to applicable revisions. Do not promise exactly-once remote operations.
- Keep the installed application separate from operator-owned configuration, credentials, state and deployment. Prefer maintained long-term-supported technologies and minimal dependencies.
