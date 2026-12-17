# Security policy

## Supported versions

No executable release is currently supported. The release support matrix will accompany the first runtime release.

## Reporting vulnerabilities

Use private vulnerability reporting if available; otherwise contact a maintainer privately through an established channel. Include affected revision, impact and safe reproduction. Do not publish secrets or exploitable details or test systems without permission.

## Design commitments

- Scope-bound authorization and revocation.
- Qualified isolation and distinct privileged effect identities.
- Attributable independent evidence where required.
- Finite resource limits and durable recovery.
- Protected operator policy and separately authorized activation.

These are proposed guarantees, not claims about a deployed implementation. See [security design](docs/design/security.md) and [dependency policy](docs/dependencies.md).
