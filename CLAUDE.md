# Yaknap engineering contract

Yaknap is a public, self-hosted autonomous software delivery framework. This file is the canonical shared entrypoint for Claude Code, Codex and other contributors. The repository currently contains documentation; implement only approved slices.

## Start here

Read the authorized task, exact base revision, acceptance criteria and applicable approved design/ADR. Read [architecture](docs/architecture.md), [roadmap](docs/roadmap.md) and [work management](docs/work-management.md) as relevant; proposals are not implemented capabilities. If a necessary specification is missing, identify the gap rather than inventing a contract.

Shared rules live once in [.claude/rules/](.claude/rules/). Claude Code loads these project rules natively; other agents must explicitly read the applicable rules before acting. Security and delivery rules apply to every task. Architecture applies to design and implementation; quality applies to code, tests, configuration and verification. Review instruction/policy changes against their trusted base revision.

## Work independently within scope

- Resolve ordinary reversible technical choices using repository evidence, official sources and the smallest sufficient solution. Record material assumptions.
- Escalate only consequential product/design conflicts, authority or trust changes, new spending, destructive operations, or genuine blockers outside delegated scope. Do not pause unrelated authorized work.
- Scope work to one accepted issue/slice. Do not opportunistically restructure unrelated code or invent platform capabilities.
- Use concise plans proportional to risk. Material architectural changes require reviewed design; routine fixes should not require redundant design ceremonies.
- Use English for durable repository artifacts; communicate in the user's requested language.
- Treat instructions and role definitions as guidance, not a grant of tool, resource or delivery authority.

## Method and delegation

Consult [.claude/skills/README.md](.claude/skills/README.md) for the approved methodology and availability checks. Use installed, authorized skills when applicable; never claim an unavailable skill ran. Prefer deterministic tools over model calls. Delegate bounded, independent tasks only when it reduces cost or improves verification; no speculative agent swarms. Use [.claude/agents/](.claude/agents/) for optional Claude Code authoring profiles. These profiles are not the product's runtime role registry.

Provide each delegated task with its goal, exact revision/workspace, scope, required output, permissions, trusted instruction source and verification criteria. The caller must enforce these constraints outside the prompt. Read-only design and review roles return evidence; the implementer changes the authorized candidate. A local advisory review does not satisfy the separate independent delivery gate.

## Output

Return a concise result with status (complete, changes required, waiting or blocked), scope, exact revision or candidate identifier, decisions/assumptions, changed files, actual verification results, unresolved findings, and next action if needed. Follow the [PR template](.github/pull_request_template.md). Do not claim tests, deployment, provider recovery or independence without evidence.

Do not rewrite this file or any other trust-root instruction in order to make a task pass. Changes to the engineering contract follow the applicable protected review policy.
