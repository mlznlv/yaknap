# Security design

Status: proposed trust and verification contract.

## Process and identity topology

The coordinator owns protected state and deterministic policy. Approved in-process extensions are part of its trusted computing base. Untrusted agents and workload code execute under separate scoped worker identities. An independent verifier receives immutable candidate/input and trusted acceptance criteria under an identity that cannot change them. A separate privileged gateway process/OS identity owns effect credentials and independently checks request scope, current authorization, fencing, evidence and target preconditions.

Do not expose coordinator state, gateway sockets, unrelated credentials or writable trusted instructions/tests to workloads. Use authenticated, typed IPC with bounded messages. Worker and verifier outputs are untrusted until collected and validated through the trusted boundary. No direct privileged client in a handler.

## Policy and independence

Use a principal/action/resource/context model with default deny and explicit forbid overriding permit, following the [Cedar authorization model](https://docs.cedarpolicy.com/auth/authorization.html). A decision includes reason, policy revision, request digest and any required approval/evidence. No policy-engine dependency is necessary for the initial fixed semantics.

For required independent evidence, all conditions must hold:

- Producer is qualified for the evidence contract and independently authenticated.
- Producer identity and write authority are distinct from the candidate writer; no shared writable candidate, trusted harness, evidence store or approval credential.
- Producer receives exact immutable inputs/candidate, applicable target revision, approved scope and trusted criteria from outside candidate control.
- Evidence binds producer, input/output digest, scope generation, policy/config revision, harness version, verdict and freshness. A changed input invalidates dependent evidence.
- Producer cannot authorize its own candidate mutation or privileged delivery. A different role name or model alone is insufficient.

Use typed evidence compatible with the [in-toto Statement](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md) model (subject digest, predicate type and predicate). The local trusted collection path is the initial authenticity boundary; portable evidence uses DSSE signatures and verified producer identity/key policy before external trust is claimed. A signature proves provenance, not correctness or independence on its own. Use audited libraries, not custom cryptography.

## Minimum execution isolation

Untrusted work requires a qualified OS-enforced boundary: dedicated unprivileged identity, read-only trusted inputs, scoped writable workspace, no host/privileged sockets, dropped capabilities, syscall and filesystem confinement, bounded CPU/memory/storage/process/time and denied-by-default network access. A rootless container with verified confinement may be a qualified minimum for the documented threat model, not an unconditional guarantee. Stronger sandbox or VM isolation is required for adversarial workloads when the baseline cannot contain the risk. Plain subprocess or prompt permissions alone are insufficient.

Do not combine untrusted content, secret access and unrestricted egress. Permit only required network destinations; use short-lived scoped credentials where supported, brokered outside candidate context. Agent provider authentication, where necessary, is restricted to that invocation and isolated from privileged effect credentials. Explicitly allow tool capabilities and endpoints per binding; optional MCP integration must use an approved server list and independently enforced permissions. No protocol grants authority by itself.

## Threats and mitigations

| Threat | Required mitigation / test |
| --- | --- |
| Spoofed submission or stale authorization | Verify immutable identity/scope; reject replay or changed scope |
| Prompt injection or privilege escalation | Treat model requests as data; deny unapproved tool/effect |
| Candidate tampering with tests or policy | Trusted inputs and independent producer; negative tampering fixture |
| Credential disclosure or path escape | Isolated identity, scoped mounts/network, bounded validated artifacts |
| Stale worker or duplicate mutation | Durable intent, fence and target reconciliation |
| Resource exhaustion | Aggregate budgets, limits, backpressure and stop controls |
| Forged or stale evidence | Authenticated producer, typed digest binding, freshness and policy check |
| Malicious plugin or release | Approved artifact/manifest, isolated untrusted workloads, separate activation |

See [verification scenarios](verification.md). A passing document review is not security qualification.
