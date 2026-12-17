<p align="center">
  <img src="docs/assets/yaknap.svg" alt="Yaknap sleeping yak" width="112" />
</p>

<h1 align="center">Yaknap</h1>
<p align="center"><strong>Ship while you sleep.</strong></p>
<p align="center">Self-hosted, configuration-driven agent orchestration for software delivery.</p>
<p align="center">
  <a href="LICENSE"><img alt="Apache-2.0 license" src="https://img.shields.io/badge/license-Apache--2.0-163D39" /></a>
  <img alt="Project status: design" src="https://img.shields.io/badge/status-design-F3C77E" />
</p>
<p align="center">
  <a href="docs/architecture.md">Architecture</a> ·
  <a href="docs/roadmap.md">Roadmap</a> ·
  <a href="docs/work-management.md">Workflow</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

Yaknap is a proposed open-source framework for defining and running autonomous engineering workflows on infrastructure you control. Configure your own roles, agent executors, models, skills, task sources, steps, transitions, verification requirements and delivery policies. Yaknap provides the orchestration, durable execution, resource coordination and evidence; it does not prescribe one development process.

The name is a nod to yak shaving: let the yak do the routine work while you focus on the decisions that matter.

> [!IMPORTANT]
> **Early design stage.** This repository currently contains documentation and project conventions only. No executable runtime, installable package, working integration or production readiness is claimed.

## Your workflow, your rules

Define a workflow by composing configured agent roles and supported deterministic steps. Choose its inputs, outputs, transitions, resource limits and evidence requirements. Reuse presets or define your own; changing a role, provider, label mapping or supported workflow composition should not require modifying Yaknap Core.

```mermaid
flowchart LR
    A["Authorized work"] --> B["Yaknap runtime"]
    C["Your workflow configuration"] --> B
    D["Configured roles and integrations"] --> B
    B --> E["Verified outcome"]
    B --> F["Execution state and evidence"]
```

Possible workflow presets:

| Preset | Example composition |
| --- | --- |
| Bug fix | Implement → test → review → deliver |
| Feature development | Discover → design → implement → QA → review → deliver |
| Research | Investigate → compare → validate findings → report |
| Security review | Inspect → assess evidence → report findings |

These are examples, not mandatory stages or fixed role names. A workflow may produce a change request, a design document or another verified artifact instead of merging code.

The engine will support a bounded set of step types and execution patterns at each release. New capabilities may require an adapter or engine extension. Workflow configuration cannot bypass trusted authorization, isolation, resource ceilings or mandatory verification and delivery gates.

## Design principles

| Principle | Intent |
| --- | --- |
| Configuration-first | Compose roles, supported workflows, integration mappings and limits without editing core. |
| Self-hosted | Keep orchestration and task execution on infrastructure controlled by the operator. |
| Provider-independent | Separate orchestration from trackers, code hosts, CI and agent executors. |
| Independent verification | The implementer cannot approve its own changes or weaken independent checks. |
| Durable execution | Preserve checkpoints, recover from interruptions and respect provider limits. |
| Explicit authorization | Public issue activity alone never authorizes agent execution. |
| Policy-driven delivery | Automate routine verified changes; escalate consequential decisions. |
| Observable by design | Trace plans, stages, timings, evidence, retries, usage and outcomes. |

## Project scope

The first target is a small modular runtime with a qualified GitHub integration and a configurable, sequential software-delivery preset. The initial pilot uses a Linux runner, Claude Code, Codex and repository-native CI, with manual merge during qualification. Other workflow compositions and integrations follow supported capabilities and demonstrated needs; the pilot is not the product's fixed workflow.

Yaknap is not a hosted AI service, a replacement for version control, or an unrestricted self-updating agent. Automatic production deployment is outside the initial scope.

## Development

- [Architecture and boundaries](docs/architecture.md)
- [Roadmap and acceptance gates](docs/roadmap.md)
- [Work management and approval policy](docs/work-management.md)
- [Contribution guidelines](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

There are no installation instructions yet. The runtime will be introduced through reviewed, tested increments.

## License

[Apache License 2.0](LICENSE).
