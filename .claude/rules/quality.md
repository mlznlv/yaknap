# Engineering quality and verification

Apply to code, tests, configuration and verification.

- Follow the accepted design and smallest independently testable slice. For behavioral changes write a failing regression test first, observe the failure, implement the minimum, then verify the passing test and relevant suite. For documentation-only changes validate links, structure and consistency instead of inventing a test command.
- Prefer deterministic checks and typed interfaces. Cover normal behavior, failure classes, boundaries and negative cases; test ports with fakes and real adapter contract tests where supported.
- Never weaken acceptance criteria, trusted tests, check requirements or security settings to make a candidate pass. Independent acceptance evidence must be outside implementer write authority.
- Test recovery, idempotency, stale evidence, cancellation, conflicting configuration, permission denial and remote ambiguity where affected. Keep provider waits distinct from engineering retry budgets.
- Use actual build/lint/type/test commands defined by the repository at the checked revision. If none exist yet, state that fact. Do not invent green results. Pin evidence to the exact candidate and relevant base/integration revision, trusted harness and policy.
- Report findings with severity, location, observed evidence, impact and a minimal corrective action. Do not silently hide skipped checks or unsupported behavior.
