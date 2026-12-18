<p align="center">
  <img src="docs/assets/yaknap.svg" alt="Yaknap sleeping yak" width="112" />
</p>

<h1 align="center">Yaknap</h1>
<p align="center"><strong>Ship while you sleep.</strong></p>
<p align="center">Self-hosted, configuration-driven orchestration for agentic engineering workflows.</p>
<p align="center">
  <a href="LICENSE"><img alt="Apache-2.0 license" src="https://img.shields.io/badge/license-Apache--2.0-163D39" /></a>
  <img alt="Project status: design" src="https://img.shields.io/badge/status-design-F3C77E" />
</p>

Yaknap is designed to run your workflows on infrastructure you control. Choose how work arrives, which agents and tools participate, how steps are composed, what evidence is required and which effects are permitted. Change supported providers, roles, integrations and policies through configuration rather than modifying the orchestration engine.

> [!IMPORTANT]
> **Design stage.** No release, supported integration or installation procedure exists yet. The repository holds an inactive walking skeleton for development; see [development](docs/development.md).

## Define the process. Bring the capabilities.

```mermaid
flowchart LR
    W["Work sources"] --> R["Yaknap runtime"]
    C["Configuration and policy"] --> R
    R <--> E["Registered capabilities"]
    R --> O["Outcomes and evidence"]
```

A workflow can produce a document, an assessment, a code change or another supported outcome. No particular role, model, issue tracker, source host, label vocabulary or development methodology is required by core.

## Design goals

| Goal | Meaning |
| --- | --- |
| Configuration-first | Define roles, bindings, workflows, policies and integration mappings declaratively. |
| Modular and extensible | Add compatible capabilities through versioned contracts without changing core orchestration. |
| Self-hosted | Separate the installable runtime from operator infrastructure, credentials and configuration. |
| Durable execution | Preserve state, recover bounded work and reconcile uncertain external effects. |
| Policy enforcement | Apply trusted authority, resource limits and evidence requirements independently of workflow order. |
| Observable | Expose current state, execution history, outcomes and verified artifacts. |
| Sustainable | Prefer long-term-supported platforms, maintained dependencies and reproducible releases. |

Each release supports an explicit set of qualified capabilities. Configuration is not arbitrary code execution and cannot grant additional authority.

## Documentation

- [Architecture](docs/architecture.md) — modules and dependency direction.
- [Configuration](docs/configuration.md) — composition and policy.
- [Extensions](docs/extensions.md) — adapter and step contracts.
- [Deployment](docs/deployment.md) — planned installation and operation.
- [Dependency policy](docs/dependencies.md) — long-term support and releases.
- [Roadmap](docs/roadmap.md) — public capability milestones.
- [Contributing](CONTRIBUTING.md) and [security](SECURITY.md).

## License

[Apache License 2.0](LICENSE).
