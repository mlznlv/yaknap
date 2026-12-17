# Dependency and support policy

Status: proposed technology baseline, reviewed 2026-12-17. This is not a resolved lockfile or tested compatibility matrix; no executable package exists yet.

## LTS-first policy

Prefer official LTS releases with documented security maintenance whenever available. Where upstream has no designated LTS channel, prefer a supported mature stable branch with the longest practical maintenance horizon, then pin an audited compatible release. Do not describe a normal release as LTS. No prereleases, end-of-life components, floating deployment versions or unreviewed auto-upgrades. Exceptions require a documented need, support evidence, risk, owner and migration path. Prefer fewer dependencies.

| Layer | Proposed baseline | Support rule |
| --- | --- | --- |
| Reference OS | Ubuntu 24.04 LTS and 26.04 LTS qualification targets | Both have documented maintenance horizons; other maintained Linux environments may qualify. No mandatory distribution. |
| Runtime | CPython 3.14 | Mature supported branch with planned security support through October 2030. Python has a maintenance lifecycle, not a separate LTS designation. Resolve current patch at implementation; qualify newer branches separately. |
| State | Python standard-library sqlite3 | Verify actual linked SQLite library, security maintenance and durability; no extra SQLite dependency merely to chase upstream. SQLite's long-term product commitment is not a per-version LTS guarantee. |
| Configuration | Pydantic v2 and PyYAML as proposed minimal dependencies | Maintained stable compatible release; verify upstream support, licensing, yanked status and advisories. No formal LTS claim without evidence. |
| Build / environment | uv, Hatchling | Pin supported stable tool and build dependency closure independently of runtime. |
| Development | pytest, Ruff, mypy | Pin stable compatible versions; development-only dependency group. |
| Optional integrations | Versioned adapters and external executables | Follow vendor-supported stable/LTS channels where available; pin actual compatible version and verify capabilities. No mandatory provider/model/harness. |

Use standard-library types, argparse, concurrency and persistence where appropriate. Add other dependencies only for demonstrated needs. Do not implement custom cryptography to avoid a vetted library. No required ORM, external workflow engine, distributed queue, web framework or universal model SDK.

## Reproducible releases

- At package foundation resolve actual stable, non-yanked compatible versions from official registries and release notes; record support horizon, license and provenance. Commit reviewed manifests and lock including hashes. Separate runtime, optional extension, development and build dependency groups.
- Pin interpreter, build tools and transitive build requirements. Use locked installation and verify a clean non-editable wheel on each claimed platform. Pin CI actions by reviewed full commit SHA if used. A wheel checksum does not fix a dependency closure.
- Audit direct, transitive, build and dev dependencies and actual installation against current advisory sources. Produce an SBOM, artifact digest and compatibility report. Blocking applicable findings fail release or require a documented time-bounded exception; no claim of vulnerability absence from one scan.
- Record actual runtime, SQLite, OS/architecture, execution environment and enabled adapter/harness versions. Qualify documented CLI and API capabilities, authentication, machine-readable results, wait classification and session behavior; reject incompatible output. No unstable or deprecated APIs without explicit supported transition.
- Use reviewed dependency updates, lock diffs, full applicable checks, compatible state/config/SPI migrations and separate activation. Evaluate security patches promptly; LTS does not mean freeze vulnerable patches. Track upcoming end-of-support.

Exact patch pins for libraries and adapter CLIs belong in verified manifests and release-specific compatibility matrices, not a manually maintained architecture table. A release must demonstrate that selected versions actually resolve, install and pass relevant tests.

## Primary references

- [CPython version lifecycle](https://devguide.python.org/versions/).
- [Ubuntu release lifecycle](https://ubuntu.com/about/release-cycle) and [SQLite long-term support](https://www.sqlite.org/lts.html).
- [Pydantic documentation](https://docs.pydantic.dev/latest/), [PyYAML releases](https://pypi.org/project/PyYAML/) and [uv locking](https://docs.astral.sh/uv/concepts/projects/sync/).
- [Python packaging specifications](https://packaging.python.org/en/latest/specifications/).

See [deployment](deployment.md) and [architecture](architecture.md).
