# Development

Status: walking skeleton for the v0.1 technical preview ([#7](https://github.com/mlznlv/yaknap/issues/7)). Nothing here is released or supported. Normal startup is inactive.

## Platform and toolchain

| Item | Selected | Provenance and rule |
| --- | --- | --- |
| Reference platform | Ubuntu 26.04 LTS, x86_64 (CI: GitHub-hosted `ubuntu-26.04`) | First qualified platform per the [dependency policy](dependencies.md). Other platforms are not qualified. |
| Interpreter | CPython 3.14 from the Ubuntu archive, package `python3.14` (observed `3.14.4-1ubuntu0.2`) | The security-maintained distribution interpreter. uv never downloads one (`UV_PYTHON_DOWNLOADS=never`). `requires-python = ">=3.14,<3.15"`. |
| Package and lock manager | uv 0.13.17 | Pinned by `tool.uv.required-version`; CI installs it with the release's published SHA-256. |
| Build backend | Hatchling 1.33.0 | Locked with hashes in the `build` group; the wheel is built without isolation from that locked environment. |
| Lint and format | Ruff 0.17.8 | `dev` group. |
| Types | mypy 2.5.0, strict | `dev` group. |
| Tests | pytest 9.2.0 | `dev` group. |
| Runtime dependencies | none | Standard library only. Adding one is a reviewed dependency change. |

`uv.lock` records every development and build dependency with hashes. The runtime closure of the wheel is empty, which the clean installation check asserts.

CI actions are pinned to full commit IDs: `actions/checkout` v7.0.1, `astral-sh/setup-uv` v10.4.2, `actions/upload-artifact` v7.0.2 and `actions/download-artifact` v8.0.2.

## Commands

The repository check entrypoint, run by CI:

```sh
bash scripts/check.sh            # everything below, in order; stops at the first failure
bash scripts/check.sh --offline  # the same without the advisory lookup
```

It runs, in the locked environment:

| Step | Command |
| --- | --- |
| Provenance | `uv --version`; interpreter, platform and SQLite versions; `dpkg-query` for `python3.14` and `libsqlite3-0` |
| Environment | `uv sync --locked` |
| Format and lint | `uv run ruff format --check`, `uv run ruff check` |
| Types | `uv run mypy` |
| Import boundaries | `uv run python tools/check_boundaries.py` |
| Tests | `uv run pytest` |
| Licenses | `uv run python tools/check_licenses.py` |
| Advisories | `uv audit --locked` (OSV; experimental in uv 0.13) |
| Build | `uv build --no-build-isolation` into `dist/` (wheel and sdist) |
| Clean installation | `bash scripts/verify-wheel.sh dist/yaknap-*-py3-none-any.whl tests/fixtures/reference` |

`verify-wheel.sh` installs the exact wheel by SHA-256 into a fresh environment in a temporary directory, with no index and no source tree. It checks that only `yaknap` is installed and imported from that environment, that startup is inactive, and that the reference command produces the expected fixture. CI runs it again in a separate job that never checks out the source, on the wheel uploaded by the check job.

## Reference fixture

The synthetic reference request is [`tests/fixtures/reference/input.json`](../tests/fixtures/reference/input.json):

```json
[{"id":"b","value":2},{"id":"a","value":1}]
```

The oracle is [`expected.json`](../tests/fixtures/reference/expected.json), `[{"id":"a","value":1},{"id":"b","value":2}]`. Results are compared as parsed JSON values, never as text. Input is a JSON array of objects with exactly `id` (non-empty string) and `value` (integer); duplicate ids or keys, other types, non-finite numbers and input over 1 MiB are refused. Items are ordered by `id` in code point order.

The fake path runs only through the explicit test command:

```sh
yaknap reference run --input tests/fixtures/reference/input.json --output result.json
```

The result is checked to contain exactly the request's items before anything is written, and the output file must not exist. #8 to #12 reuse this fixture as the first real request; do not build a parallel prototype.

## Command line

| Command | Behavior |
| --- | --- |
| `yaknap`, `yaknap start [--config FILE]` | Inactive. Without `--config`, the inactive default. With it, the file must be valid configuration; `runtime.active = true` is refused because no source, executor or effect is qualified. |
| `yaknap version` | Product version and configuration schema version. |
| `yaknap reference run --input FILE --output FILE` | The fake source, fake operation and local result. |

Exit status: `0` success, `2` invalid usage, configuration or input, `3` a capability this release does not provide, `4` a file that cannot be read or written.

## Versions and provisional contracts

| Contract | Version | Status |
| --- | --- | --- |
| Product | `0.1.0.dev0` (PEP 440, `src/yaknap/__init__.py`) | Development version before the v0.1 preview. |
| Configuration schema | `config_version = 1` | Provisional. TOML with `config_version` and an optional `[runtime]` table holding only `active` (boolean, default `false`). Unknown keys and other versions are refused. |
| State schema | not introduced | Introduced with the first persisted state (#8). |
| Event schema | not introduced | Introduced with the first emitted event. |
| Reference request and result | `yaknap.domain.reference` | Provisional typed boundary for #8 to #12. |
| Ports | `yaknap.contracts.reference` | Provisional `ReferenceSource`, `ReferenceOperation` and `ReferenceSink` protocols. |

Release artifact identity is the wheel file name and its SHA-256; two builds of the same tree were observed to be byte-identical. CI prints it and records it in `SHA256SUMS` beside the uploaded wheel. The wheel is not published to a package index.

## Module boundaries

`tools/check_boundaries.py` enforces the [architecture](architecture.md)'s dependency direction and refuses import cycles:

| Layer | May import |
| --- | --- |
| `domain` | the domain and pure standard library modules; no I/O |
| `contracts` | domain, contracts; standard library only |
| `configuration` | domain, configuration; standard library only |
| `application` | domain, contracts, configuration, application; standard library only |
| `adapters` | domain, contracts, configuration, adapters |
| `composition`, `cli`, `__main__` | anything (the composition root) |

Only the composition root imports adapters, and core layers import no third-party module, so no concrete vendor adapter reaches core. A negative fixture under `tests/fixtures/boundaries/` plants one violation of each rule.

## Limitations

- Qualified on Ubuntu 26.04 x86_64 by CI. A local run on Ubuntu 26.04 aarch64 in a container also passed; aarch64 is not a claimed platform.
- `uv audit` is experimental in uv 0.13 and depends on the OSV service; `--offline` skips it.
- The license check reads installed metadata and accepts only the allowlist in `tools/check_licenses.py`.
- No SBOM, provenance attestation or package index release yet; those belong to the release issues.
