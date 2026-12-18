#!/usr/bin/env bash
# Install one built wheel into a fresh environment outside any source tree and smoke it:
# the exact wheel by hash, no index, no other distribution; inactive startup; the reference
# fixture through the explicit test command, compared as parsed JSON.
#
# Usage: verify-wheel.sh WHEEL FIXTURE_DIR   (FIXTURE_DIR holds input.json and expected.json)
# Needs uv and CPython 3.14 (UV_PYTHON may name it). Uses no network.
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: verify-wheel.sh WHEEL FIXTURE_DIR" >&2; exit 2; }
wheel=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
fixtures=$(cd "$2" && pwd)
[ -f "$wheel" ] && [ -f "$fixtures/input.json" ] && [ -f "$fixtures/expected.json" ] || {
  echo "verify-wheel: missing wheel or fixture" >&2; exit 2; }

export UV_PYTHON_DOWNLOADS=never UV_NO_MANAGED_PYTHON=1 UV_NO_CONFIG=1 UV_OFFLINE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
mkdir wheels
cp "$wheel" wheels/
name=$(basename "$wheel")
version=$(printf '%s' "$name" | cut -d- -f2)

uv venv --quiet --python "${UV_PYTHON:-python3.14}" env
digest=$(env/bin/python -c 'import hashlib, sys; print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())' "wheels/$name")
printf 'yaknap==%s --hash=sha256:%s\n' "$version" "$digest" > requirements.txt
echo "wheel $name sha256:$digest"
uv pip install --quiet --python env/bin/python --no-index --find-links wheels --require-hashes -r requirements.txt

installed=$(uv pip list --python env/bin/python --format freeze)
echo "installed: $installed"
[ "$installed" = "yaknap==$version" ] || { echo "verify-wheel: unexpected distributions" >&2; exit 1; }
location=$(env/bin/python -c 'import yaknap; print(yaknap.__file__)')
case "$location" in
  "$work"/env/*) echo "imported from $location" ;;
  *) echo "verify-wheel: yaknap imported from $location, not the installed wheel" >&2; exit 1 ;;
esac

startup=$(env/bin/yaknap)
echo "$startup"
case "$startup" in *inactive*) ;; *) echo "verify-wheel: startup is not inactive" >&2; exit 1 ;; esac
env/bin/yaknap version

env/bin/yaknap reference run --input "$fixtures/input.json" --output result.json
env/bin/python - "$fixtures/expected.json" result.json <<'PY'
import json, sys
expected, actual = (json.load(open(path, encoding="utf-8")) for path in sys.argv[1:])
assert actual == expected, f"reference result {actual!r} != expected {expected!r}"
print("reference result matches the expected fixture")
PY
echo "verify-wheel: ok"
