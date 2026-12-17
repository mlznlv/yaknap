# 0002 — Configuration and extension boundary

Status: proposed.

## Context

Users compose workflows and capabilities without changing core. Configuration must be predictable and compatible across releases; extensibility must not enlarge authority implicitly.

## Options and decision

Choose TOML with strict typed validation and explicit references over YAML with implicit deep merges or executable configuration. JSON remains a machine interchange format. Generate versioned JSON Schema and provide effective configuration explanation. Reject unknown and ambiguous values.

Choose a narrow public capability SPI and explicit registration over a public interface for every internal module. Use a second concrete implementation to validate each supported extension contract; keep storage, artifacts and audit internal initially. Separately packaged extensions use approved entry points and the same contracts; in-process code is trusted, not sandboxed.

## Consequences

Configuration is less magical and may be more explicit. Users cannot invent unsupported primitives. Internal modules remain replaceable without prematurely promising public compatibility. A compatible new capability must be demonstrable with an unchanged core wheel. Qualify version mismatch, package approval, role addition, graph change and authorization denial before stable release.

See [configuration](../configuration.md), [extensions](../extensions.md) and [verification scenarios](../design/verification.md).
