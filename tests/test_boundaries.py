"""The import-boundary checker: the package passes, and a planted violation of each rule fails."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_boundaries  # noqa: E402

FIXTURE = Path(__file__).parent / "fixtures" / "boundaries"


def messages(root: Path, package: str) -> set[str]:
    return {str(violation) for violation in check_boundaries.check(root, package)}


def test_the_package_has_no_boundary_violation() -> None:
    assert check_boundaries.check(ROOT / "src", "yaknap") == []


def test_every_rule_is_enforced_on_the_negative_fixture() -> None:
    assert messages(FIXTURE, "badpkg") == {
        "badpkg:3: badpkg may not import badpkg.domain",
        "badpkg.adapters.vendor:3: adapters may not import badpkg.application",
        "badpkg.adapters.vendor:3: adapters may not import badpkg.application.service",
        "badpkg.application.service:0: import cycle: "
        "badpkg.application.service -> badpkg.application.other -> badpkg.application.service",
        "badpkg.application.service:1: core module imports third-party requests",
        "badpkg.contracts.port:1: contracts may not import badpkg.cli",
        "badpkg.domain.model:1: the domain may not import os: no I/O in the domain",
        "badpkg.domain.model:4: only the composition root may import badpkg.adapters.vendor",
        "badpkg.domain.model:7: only the composition root may import badpkg.adapters",
        "badpkg.domain.model:7: only the composition root may import badpkg.adapters.vendor",
    }


def test_adapters_and_the_composition_root_may_use_third_party_modules() -> None:
    found = messages(FIXTURE, "badpkg")
    assert not any("vendor_sdk" in message for message in found)
    assert not any(message.startswith("badpkg.cli:") for message in found)


def test_the_command_line_reports_violations(capsys: object) -> None:
    assert check_boundaries.main(["--root", str(FIXTURE), "--package", "badpkg"]) == 1
    assert check_boundaries.main(["--root", str(ROOT / "src"), "--package", "yaknap"]) == 0
    assert check_boundaries.main(["--root", str(FIXTURE), "--package", "absent"]) == 2
