"""The command line: inactive startup, configuration handling and the explicit reference command."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from yaknap import __version__
from yaknap.cli import main
from yaknap.configuration import INACTIVE, InvalidConfiguration, RuntimeConfiguration, parse


@pytest.mark.parametrize("argv", [[], ["start"]])
def test_normal_startup_is_inactive(argv: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(argv) == 0
    out = capsys.readouterr().out
    assert "inactive" in out
    assert __version__ in out


def test_an_inactive_configuration_stays_inactive(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    config = tmp_path / "yaknap.toml"
    config.write_text("config_version = 1\n[runtime]\nactive = false\n", encoding="utf-8")
    assert main(["start", "--config", str(config)]) == 0
    assert "inactive" in capsys.readouterr().out


def test_activation_is_refused_in_this_release(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    config = tmp_path / "yaknap.toml"
    config.write_text("config_version = 1\n[runtime]\nactive = true\n", encoding="utf-8")
    assert main(["start", "--config", str(config)]) == 3
    captured = capsys.readouterr()
    assert "not available" in captured.err
    assert captured.out == ""


def test_a_missing_explicit_configuration_is_an_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main(["start", "--config", str(tmp_path / "absent.toml")]) == 2
    assert "cannot read configuration" in capsys.readouterr().err


@pytest.mark.parametrize(
    "text",
    [
        "config_version = ",
        "",
        "config_version = 2\n",
        'config_version = "1"\n',
        "config_version = 1\nunknown = true\n",
        "config_version = 1\nruntime = 1\n",
        "config_version = 1\n[runtime]\nactive = 1\n",
        "config_version = 1\n[runtime]\nactive = false\nworkers = 2\n",
        "config_version = 1\nx = " + "[" * 100_000 + "]" * 100_000 + "\n",
        "config_version = " + "9" * 5_000 + "\n",
    ],
    ids=[
        "syntax",
        "empty",
        "future-version",
        "text-version",
        "unknown-key",
        "runtime-not-table",
        "active-not-bool",
        "unknown-runtime-key",
        "deep-nesting",
        "long-integer",
    ],
)
def test_invalid_configuration_is_refused(
    tmp_path: Path, text: str, capsys: pytest.CaptureFixture[str]
) -> None:
    config = tmp_path / "yaknap.toml"
    config.write_text(text, encoding="utf-8")
    assert main(["start", "--config", str(config)]) == 2
    assert "invalid configuration" in capsys.readouterr().err
    with pytest.raises(InvalidConfiguration):
        parse(text)


def test_a_configuration_that_is_not_utf8_is_refused(tmp_path: Path) -> None:
    config = tmp_path / "yaknap.toml"
    config.write_bytes(b"config_version = 1\n# \xff\n")
    assert main(["start", "--config", str(config)]) == 2


def test_the_default_configuration_is_inactive() -> None:
    assert RuntimeConfiguration(active=False) == INACTIVE
    assert parse("config_version = 1\n") == INACTIVE


def test_version_reports_product_and_schema(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["version"]) == 0
    assert capsys.readouterr().out.strip() == f"yaknap {__version__} config_version=1"


def test_the_reference_command_writes_the_expected_result(
    tmp_path: Path, reference_input: Path, reference_expected: Path
) -> None:
    output = tmp_path / "result.json"
    assert main(["reference", "run", "--input", str(reference_input), "--output", str(output)]) == 0
    assert json.loads(output.read_bytes()) == json.loads(reference_expected.read_bytes())


@pytest.mark.parametrize(
    "text",
    [
        '[{"id":"a"}]',
        "[" * 100_000 + "]" * 100_000,
        '[{"id":"a","value":' + "9" * 5_000 + "}]",
    ],
    ids=["missing-key", "deep-nesting", "long-integer"],
)
def test_the_reference_command_reports_malformed_input(
    tmp_path: Path, text: str, capsys: pytest.CaptureFixture[str]
) -> None:
    source = tmp_path / "input.json"
    source.write_text(text, encoding="utf-8")
    assert main(["reference", "run", "--input", str(source), "--output", str(tmp_path / "out.json")]) == 2
    assert "invalid reference input" in capsys.readouterr().err


def test_the_reference_command_reports_file_errors(tmp_path: Path, reference_input: Path) -> None:
    assert (
        main(["reference", "run", "--input", str(tmp_path / "absent.json"), "--output", str(tmp_path / "o")])
        == 4
    )
    existing = tmp_path / "existing.json"
    existing.write_text("", encoding="utf-8")
    assert main(["reference", "run", "--input", str(reference_input), "--output", str(existing)]) == 4


def test_usage_errors_exit_2() -> None:
    with pytest.raises(SystemExit) as exit_:
        main(["reference", "run"])
    assert exit_.value.code == 2


def test_the_module_entry_point_runs(tmp_path: Path) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "yaknap"], cwd=tmp_path, capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    assert "inactive" in result.stdout
