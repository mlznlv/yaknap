<p align="center">
  <img src="docs/assets/yaknap.svg" alt="Yaknap sleeping yak" width="112" />
</p>

<h1 align="center">Yaknap</h1>
<p align="center"><strong>Ship while you sleep.</strong></p>
<p align="center">Self-hosted autonomous software delivery, with independent verification and policy-driven automation.</p>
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

Yaknap is a proposed open-source framework that turns authorized work items into verified software changes. It is designed to coordinate independent agents on infrastructure you control, respect provider capacity, and retain evidence of every meaningful execution decision.

The name is a nod to yak shaving: let the yak do the routine work while you focus on the decisions that matter.

> [!IMPORTANT]
> **Early design stage.** This repository currently contains documentation and project conventions only. No executable runtime, installable package, working integration or production readiness is claimed.

## The intended workflow

```mermaid
flowchart TD
    A["Approved work item"] --> B["Admission & scheduling"]
    B --> C["Isolated implementer"]
    C --> D["Deterministic tests & independent QA"]
    D --> E["Independent review"]
    E -->|Changes needed| C
    E -->|Verified revision| F["Delivery policy"]
    F -->|Routine change| G["Automatic merge"]
    F -->|Approval required| H["Owner decision"]
    H -->|Approved| G
    B -.-> I["Execution audit & observability"]
    C -.-> I
    E -.-> I
    F -.-> I
```

## Design principles

| Principle | Intent |
| --- | --- |
| Self-hosted | Keep orchestration and task execution on infrastructure controlled by the operator. |
| Provider-independent | Separate orchestration from trackers, code hosts, CI and agent executors. |
| Independent verification | The implementer cannot approve its own changes or weaken independent checks. |
| Durable execution | Preserve checkpoints, recover from interruptions and respect provider limits. |
| Explicit authorization | Public issue activity alone never authorizes agent execution. |
| Policy-driven delivery | Automate routine verified changes; escalate consequential decisions. |
| Observable by design | Trace plans, stages, timings, evidence, retries, usage and outcomes. |

## Project scope

The initial target is one qualified GitHub integration and a small, modular runtime. Additional providers follow demonstrated needs. The initial pilot is planned around a separately deployed Linux runner, Claude Code for implementation, Codex for review and repository-native CI.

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
