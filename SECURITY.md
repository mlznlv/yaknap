# Security policy

## Supported versions

Yaknap is in the design stage. No executable version is currently supported. The release support matrix will be published before the first runtime release.

## Reporting vulnerabilities

Use private vulnerability reporting if available. Otherwise contact a maintainer through an established private channel. Include the affected revision, impact and safe reproduction details. Do not publish secrets or exploitable details, or test systems without permission.

## Design commitments

Trusted scope-bound authorization, qualified isolation, separate privileged effects and independent evidence, configurable resource ceilings, durable recovery and protected operator policy. Workflows cannot grant themselves authority. Credentials and private deployment information must stay outside public source and exported evidence.

See [runtime design](docs/design/runtime-v1.md) and [dependency policy](docs/dependencies.md). These are proposed guarantees, not claims about a deployed implementation.
