# Dependency and support policy

Status: proposed baseline, not a resolved or qualified dependency matrix.

## LTS-first

Prefer official LTS releases with documented maintenance windows. Where no designated LTS exists, require a maintained stable release, verified security/support status, license and compatible lock. No prerelease, EOL component, floating deployment version or unreviewed upgrade. Record justified exceptions and migration paths. LTS is not a reason to freeze vulnerable patches.

| Layer | Baseline / qualification rule |
| --- | --- |
| Reference platform | Maintained Linux LTS; first qualify Ubuntu 26.04 LTS, qualify other platforms separately |
| Python | CPython 3.14 supported branch, security horizon October 2030; no official Python LTS designation |
| Interpreter distribution | Prefer security-maintained distribution CPython when compatible. On platforms without 3.14, explicitly qualify a pinned separately maintained interpreter distribution; do not replace system Python or assume OS support covers it. |
| Local state candidate | Standard-library sqlite3; verify actual linked SQLite and security fixes |
| Configuration | tomllib (stdlib), Pydantic v2 candidate for strict schemas |
| Build and development | uv, Hatchling, pytest, Ruff, mypy candidates; pin maintained compatible releases |
| Durable backend and extensions | Select only after ADR/contract evidence; no mandatory provider, model or external engine |

For the SQLite candidate, qualify local durable filesystem and actual runtime library, including upstream WAL-reset fix or vendor backport if WAL is used. Prefer WAL with synchronous FULL only after version, durability and backup tests; otherwise use qualified rollback journal mode. Enable foreign_keys per connection, bounded busy_timeout and explicit BEGIN IMMEDIATE for writes. Protected OS lock plus durable epoch; use consistent online backup or stopped copy, matching artifact manifest and restore verification. No unsupported network filesystem.

## Release requirements

- Resolve compatible stable direct/transitive runtime, build, dev and optional extension dependencies. Keep supported package constraints separate from exact application locks. Pin actual interpreter and toolchain; lock artifacts and hashes; audit build isolation and dependency closure. Use uv.lock for development and evaluate standards-based [pylock.toml (PEP 751)](https://peps.python.org/pep-0751/) for consumer installation.
- Build a clean non-editable wheel on claimed platforms. Pin third-party CI actions to reviewed immutable commit IDs where applicable. Verify license/provenance, advisory status and actual installed SQLite/OS/adapter versions.
- Produce SBOM in SPDX or CycloneDX format, artifact digests and build provenance following applicable [SLSA](https://slsa.dev/) guidance. For a package index release, use trusted publishing and [PEP 740](https://peps.python.org/pep-0740/) attestations where supported. No claimed SLSA level without evidence.
- Use reviewed lock updates, vulnerability checks, compatibility/negative tests and documented time-bounded exceptions. OpenSSF Scorecard can supplement, not replace, review. Track support expiry and upgrade before end of maintenance.
- Qualify actual external executable/API capabilities and supported session behavior. Unsupported or deprecated behavior fails closed; no automatic installation or unreviewed remote fallback.

Exact patch pins belong in implementation manifests and release matrix, not speculative tables. The walking skeleton's selected platform, interpreter, toolchain and lock are recorded in [development](development.md). The [durable execution ADR](adr/0001-durable-execution.md) governs backend choice.

## References

[CPython lifecycle](https://devguide.python.org/versions/), [Ubuntu release lifecycle](https://ubuntu.com/about/release-cycle), [SQLite WAL](https://sqlite.org/wal.html), [SQLite synchronous settings](https://sqlite.org/pragma.html#pragma_synchronous), [Python packaging specifications](https://packaging.python.org/en/latest/specifications/), [uv lock and sync](https://docs.astral.sh/uv/concepts/projects/sync/).
