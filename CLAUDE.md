# Yaknap contributor instructions

Read the assigned scope and relevant [architecture](docs/architecture.md), accepted design decisions and [contribution policy](CONTRIBUTING.md). This is the shared entrypoint; [AGENTS.md](AGENTS.md) points here.

- Keep the orchestration kernel independent of concrete providers, workflows, roles, external labels and deployment topology. Follow [architecture rules](.claude/rules/architecture.md).
- Follow the [security](.claude/rules/security.md) and [verification](.claude/rules/quality.md) requirements. Use actual repository checks at the reviewed revision (`bash scripts/check.sh`, see [development](docs/development.md)); report skipped or unavailable checks.
- Resolve ordinary reversible implementation decisions within scope. Obtain the applicable authorization for consequential changes to architecture, trust, permissions or deployment.
- Keep changes focused, with English repository artifacts and evidence of the exact revision reviewed. Do not invent implemented capabilities or approval.
- Write commit subjects, branch names and pull request titles by the [commit and branch rules](CONTRIBUTING.md#commits-and-branches): `<type>: <description>`, `<type>/<description>`, and no trace of the AI tools used.
- Keep personal agent profiles, model choices, skills, credentials and deployment settings outside this repository. Contributor tools and methods are optional; no specific harness is a product dependency.

A contributor instruction is not an authorization or sandbox. Enforce security through qualified execution boundaries and trusted policy. Changes to trusted instructions are reviewable.
