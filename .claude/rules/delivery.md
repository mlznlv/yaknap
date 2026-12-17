# Work and delivery

Apply to every task.

- Read the accepted scope and dependency state; use a dedicated branch/workspace and small reviewable commits. Do not modify the main branch directly. The publisher or authorized integration owns publication and merge, not a coding subagent.
- Use one source of truth for approved specs and one issue graph for execution. Keep work tracker intent, runtime state and historical evidence separate. Do not create a second manual status queue.
- Independent review must inspect the exact candidate and trusted requirements, not rely on the implementer's self-report. Missing, stale or invalid evidence is not a pass. Reverify after repair or revision changes.
- Initially use manual merge during pilot qualification. Once qualified and explicitly enabled, routine verified changes may merge by deterministic policy; explicit approval requirements and mandatory policy gates require the authorized decision on the current revision. Failed or ambiguous checks block delivery.
- Preserve durable concise plans, assumptions, test results, findings and action outcomes; distinguish active execution, queue and provider waits. Do not store raw prompts, credentials, private reasoning or unrestricted transcripts. Unknown provider usage remains unknown, not zero.
- Keep release, qualification and activation separate. A pinned stable installed release may develop its successor; a candidate cannot install itself. Migration/rollback must reconcile remote effects and avoid overlapping schedulers.
