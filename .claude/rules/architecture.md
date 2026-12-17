# Architecture and configuration

Apply to design, implementation and configuration changes.

- Use a modular monolith with explicit typed domain semantics and ports/adapters. Core must not depend on vendor payloads, deployment tools or a concrete adapter. Keep composition and I/O at the edges.
- Configuration owns project/branch names, label and field mappings, provider and model selections, arbitrary role identifiers, skills, workflows, limits, paths, integrations and policies. Built-in presets are explicit replaceable configuration; do not encode role names or provider choices in core.
- Distinguish provider, executor, model, role, agent binding, workflow and policy. A role is a user-defined identifier, not a class hierarchy. Adding a role using supported capabilities needs no source edit or release.
- Validate versioned configuration, capability contracts and references before activation. Pin the effective config and instruction/policy revisions for runs. Intersect trusted floors/ceilings with project choices; never use arbitrary executable configuration.
- Persist authoritative state and action intent before external effects. Reconcile uncertain outcomes, use stable identities and expected revisions, fence stale writers and distinguish wait from failure. Do not promise exactly-once behavior across remote APIs.
- Keep modules focused, interfaces narrow and dependencies intentional. Use explicit types, composition, testable clocks/IO boundaries and meaningful errors. Avoid speculative abstractions, microservices or infrastructure until evidence justifies them.
- Homelab consumes a pinned standalone release. Do not embed private deployment logic or application orchestration in Ansible. Preserve isolation/publisher boundaries and prove behavior during extraction.
