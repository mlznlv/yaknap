# Claude Code authoring configuration

This directory contains optional authoring presets for contributors to Yaknap, not the configuration schema of Yaknap itself. [CLAUDE.md](../CLAUDE.md) is the common entrypoint, and [AGENTS.md](../AGENTS.md) points to it. Shared rules are maintained once in [rules/](rules/); the per-agent bodies describe only the role-specific inputs, outputs and responsibilities.

## Profiles

| Agent | Default model alias | Role |
| --- | --- | --- |
| discovery | haiku | Read-only repo and requirement discovery |
| architect | opus | Architecture decisions, threat model and contract alternatives |
| planner | sonnet | Dependency-aware plans and acceptance criteria |
| implementer | sonnet | Scoped implementation, tests and repairs |
| qa | sonnet | Read-only independent acceptance design and evidence assessment |
| review-advisor | sonnet | Read-only local review, not the external independent gate |
| security-auditor | opus | Read-only trust-boundary and security review |

Model aliases are editable authoring defaults; actual availability and resolution depend on the authorized installed harness. Use stronger models only when warranted, and keep delegated work bounded. No automatic spawning hierarchy is configured. The implementer receives normal edit and command tools only within the operator's isolation/permission boundary. Read-only profiles have no shell or file-write tool. A tool list is not an OS sandbox, and repository settings are not a trusted security boundary.

The required independent delivery review may use another provider (initially Codex); the review-advisor does not replace it. QA and review profiles need the exact candidate, trusted base instructions and an independently captured diff/test evidence supplied through their authorized execution context. They must report insufficient evidence rather than guess.

## Setup and qualification

- Use an approved Claude Code version and supported provider account. Check the installed version, project instruction loading and recognized agents in a fresh session. Use the vendor's current diagnostics rather than assuming options exist.
- Check that each profile loads, resolves its configured model, has only intended tools, and receives the shared rules. Verify read-only profiles cannot write or invoke a shell; confirm normal edit/test tools work only in a scoped implementer workspace.
- Check that Codex follows the AGENTS.md pointer, reads CLAUDE.md and applicable rules at the trusted revision, and reports the loaded sources. A Markdown link is not guaranteed automatic inclusion; the invoking harness must explicitly supply or require the trusted instructions if discovery fails. Do not duplicate the file to fix loading.
- See [skills/README.md](skills/README.md) for the Superpowers skill catalog and availability checks.
- Exercise negative cases: unapproved public issue, requested policy weakening, attempt to write from a read-only role, missing test evidence, modified candidate instructions, and provider wait. Verify actual behavior before unattended qualification.
- settings.json is a conservative project preset: normal permission mode, no automatic memory drift. It does not configure credentials, install plugins, enable hooks or grant broad permissions. Keep machine-specific overrides local and untracked; enforce restrictions independently of candidate-editable files.

Authoritative reference: [Claude Code subagents](https://code.claude.com/docs/en/sub-agents), [project instructions](https://code.claude.com/docs/en/memory), [settings](https://code.claude.com/docs/en/settings), [Codex project instructions](https://developers.openai.com/codex/guides/agents-md).
