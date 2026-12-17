"""List every installed distribution with its license, and fail on one that is not allowed.

Run inside the locked environment (``uv run --locked python tools/check_licenses.py``). The
license comes from the PEP 639 ``License-Expression`` field, else the trove classifiers, else
the free-text ``License`` field. Every identifier of an expression must be on the allowlist;
an unknown or missing license fails. Changing the allowlist is a reviewed policy change.
"""

import re
import sys
from importlib import metadata

ALLOWED = {"Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MIT", "MPL-2.0", "PSF-2.0"}
CLASSIFIERS = {
    "License :: OSI Approved :: Apache Software License": "Apache-2.0",
    "License :: OSI Approved :: BSD License": "BSD-3-Clause",
    "License :: OSI Approved :: ISC License (ISCL)": "ISC",
    "License :: OSI Approved :: MIT License": "MIT",
    "License :: OSI Approved :: Mozilla Public License 2.0 (MPL 2.0)": "MPL-2.0",
    "License :: OSI Approved :: Python Software Foundation License": "PSF-2.0",
}
TEXT = {
    "mit": "MIT",
    "mit license": "MIT",
    "apache 2.0": "Apache-2.0",
    "apache-2.0": "Apache-2.0",
    "bsd": "BSD-3-Clause",
    "bsd-3-clause": "BSD-3-Clause",
    "bsd-2-clause": "BSD-2-Clause",
}


def license_of(distribution: metadata.Distribution) -> str | None:
    fields = distribution.metadata
    expression = fields.get("License-Expression")
    if expression:
        return str(expression).strip()
    found = sorted({CLASSIFIERS[c] for c in fields.get_all("Classifier") or [] if c in CLASSIFIERS})
    if found:
        return " OR ".join(found)
    text = str(fields.get("License") or "").strip().lower()
    return TEXT.get(text)


def allowed(expression: str) -> bool:
    identifiers = [t for t in re.split(r"[\s()]+", expression) if t and t not in {"OR", "AND"}]
    return bool(identifiers) and all(identifier in ALLOWED for identifier in identifiers)


def main() -> int:
    failures = 0
    rows = sorted(
        (str(d.metadata["Name"]).lower(), d.version, license_of(d)) for d in metadata.distributions()
    )
    for name, version, expression in rows:
        ok = expression is not None and allowed(expression)
        failures += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}=={version} {expression or 'unknown license'}")
    print(f"check_licenses: {len(rows)} distributions, {failures} not allowed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
