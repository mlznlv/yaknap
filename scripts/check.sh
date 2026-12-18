#!/usr/bin/env bash
# The repository check entrypoint, also run by CI: interpreter and toolchain provenance, then
# the locked lint, format, type, import-boundary, test, license, advisory, build and
# clean-wheel-install checks. Stops at the first failure.
#
# Needs uv 0.13.17 (pyproject.toml enforces it) and CPython 3.14; set UV_PYTHON to choose the
# interpreter. Never downloads an interpreter. The network is used to verify the lock against
# the index and for the advisory lookup; `--offline` skips the advisory lookup.
set -euo pipefail
cd "$(dirname "$0")/.."

audit=1
for argument in "$@"; do
  case "$argument" in
    --offline) audit=0 ;;
    *) echo "usage: scripts/check.sh [--offline]" >&2; exit 2 ;;
  esac
done

export UV_PYTHON_DOWNLOADS=never UV_NO_MANAGED_PYTHON=1 UV_LOCKED=1
step() { printf '\n== %s\n' "$*"; "$@"; }

step uv --version
step uv sync --locked
step uv run python -c '
import platform, sqlite3, sys
print("python", platform.python_version(), platform.python_implementation(), sys.executable)
print("platform", platform.platform())
print("sqlite", sqlite3.sqlite_version)'
if command -v dpkg-query >/dev/null; then
  step dpkg-query --show python3.14 libsqlite3-0 || true
fi
step uv run ruff format --check
step uv run ruff check
step uv run mypy
step uv run python tools/check_boundaries.py
step uv run pytest
step uv run python tools/check_licenses.py
if [ "$audit" = 1 ]; then
  # Experimental in uv 0.13; the advisory source is OSV. Acknowledged explicitly.
  step uv audit --locked --preview-features audit-command
else
  printf '\n== uv audit skipped (--offline)\n'
fi
rm -rf dist
# Build with the locked build group, in the synced environment, not an unlocked isolated one.
environment_python=$(uv run python -c 'import sys; print(sys.executable)')
step uv build --no-build-isolation --python "$environment_python" --out-dir dist
step bash scripts/verify-wheel.sh dist/yaknap-*-py3-none-any.whl tests/fixtures/reference
