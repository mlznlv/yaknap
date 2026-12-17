# Verification scenarios

Status: planned executable acceptance; no checks are claimed implemented.

| Invariant | Stimulus | Observable pass condition |
| --- | --- | --- |
| INV-CONFIG | Change a permitted binding and define an unknown role | Same core wheel executes the new valid configuration; invalid override rejected |
| INV-EXT | Install an approved independent extension, then an incompatible one | First runs without core change; second is rejected before activation |
| INV-AUTH | Submit untrusted work, change approved material scope, revoke while waiting | No unauthorized agent invocation or new privileged effect |
| INV-STATE | Interrupt before/after launch or result commit; restart | One active fenced claim; committed results not rerun; stale result rejected |
| INV-EFFECT | Simulate timeout after remote accepts mutation | Reconciliation observes one effect; uncertainty blocks rather than duplicates |
| INV-EVIDENCE | Candidate changes tests, role name, or input after review | Required evidence rejected; separate producer and exact digest required |
| INV-BOUND | Exhaust one resource group while another has capacity | Unrelated eligible work progresses; ceilings respected across restart |
| INV-AUDIT | Stop exporter, dispose workspace, restore state | Required evidence persists; deduplicated replay and bounded backlog |
| Portability | Execute source-free artifact workflow and a distinct integrated workflow | Same engine and policy; no mandatory vendor or delivery lifecycle |
| Operability | Install, upgrade and restore a qualified release | Verified artifacts and compatible state; no overlapping coordinators or replayed effects |

Exercise negative cases with deterministic fixtures, contract tests and real qualified boundary probes. Record exact revision, versions, commands, observed outcomes and limitations. Define concrete fixture input, failure injection point, resource ceiling and time bound in each slice before implementation. Publish measured recovery and throughput envelopes rather than inventing performance targets. Security assertions require actual process/identity tests. No runtime guarantee is established by documentation alone.
