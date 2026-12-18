"""Command line interface.

Normal startup is inactive: ``yaknap`` and ``yaknap start`` read the optional configuration
and report that no work source, executor or effect is enabled. The reference path runs only
through the explicit ``yaknap reference run`` test command.

Exit status: 0 success, 2 invalid usage, configuration or input, 3 a requested capability
that this release does not provide, 4 a file that cannot be read or written.
"""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from yaknap import __version__
from yaknap.composition import run_local_reference
from yaknap.configuration import (
    CONFIG_SCHEMA_VERSION,
    INACTIVE,
    InvalidConfiguration,
    RuntimeConfiguration,
    parse,
)
from yaknap.domain.reference import InvalidInput

OK, INVALID, UNAVAILABLE, IO_FAILED = 0, 2, 3, 4
CONFIG_LIMIT = 1 << 16  # bytes


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="yaknap", description="Yaknap technical preview skeleton.")
    parser.add_argument("--version", action="version", version=f"yaknap {__version__}")
    commands = parser.add_subparsers(dest="command")
    start = commands.add_parser("start", help="start the runtime; inactive in this release")
    start.add_argument("--config", type=Path, help="configuration file (TOML, config_version 1)")
    commands.add_parser("version", help="print the product and schema versions")
    reference = commands.add_parser("reference", help="the synthetic reference path (test command)")
    actions = reference.add_subparsers(dest="action", required=True)
    run = actions.add_parser("run", help="run the fake source, the fake operation and the local result")
    run.add_argument("--input", type=Path, required=True, help="reference input JSON file")
    run.add_argument("--output", type=Path, required=True, help="result JSON file to create; must not exist")
    return parser


def _error(message: str) -> None:
    print(f"yaknap: {message}", file=sys.stderr)


def _load(path: Path | None) -> RuntimeConfiguration:
    if path is None:
        return INACTIVE
    with path.open("rb") as source:
        data = source.read(CONFIG_LIMIT + 1)
    if len(data) > CONFIG_LIMIT:
        raise InvalidConfiguration(f"larger than {CONFIG_LIMIT} bytes")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise InvalidConfiguration("not UTF-8") from None
    return parse(text)


def _start(config: Path | None) -> int:
    try:
        configuration = _load(config)
    except InvalidConfiguration as error:
        _error(f"invalid configuration {config}: {error}")
        return INVALID
    except OSError as error:
        _error(f"cannot read configuration {config}: {error.strerror or error}")
        return INVALID
    if configuration.active:
        _error("activation is not available in this release; no work source, executor or effect is qualified")
        return UNAVAILABLE
    print(f"yaknap {__version__}: inactive. No work source, executor or effect is enabled.")
    return OK


def _reference(input_path: Path, output_path: Path) -> int:
    try:
        result = run_local_reference(input_path, output_path)
    except InvalidInput as error:
        _error(f"invalid reference input: {error}")
        return INVALID
    except FileExistsError:
        _error(f"{output_path} already exists; the result is written to a new file only")
        return IO_FAILED
    except OSError as error:
        _error(f"{error.filename or input_path}: {error.strerror or error}")
        return IO_FAILED
    print(f"yaknap: wrote {len(result.items)} items to {output_path}")
    return OK


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "version":
        print(f"yaknap {__version__} config_version={CONFIG_SCHEMA_VERSION}")
        return OK
    if args.command == "reference":
        return _reference(args.input, args.output)
    return _start(getattr(args, "config", None))
