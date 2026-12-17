"""Check the package's import boundaries and refuse import cycles.

Rules, by the first component below the package:

- domain:        the standard library's pure modules and the domain only; no I/O.
- contracts:     the domain and contracts; standard library only.
- configuration: the domain and configuration; standard library only.
- application:   the domain, contracts, configuration and application; standard library only.
- adapters:      anything internal except application, composition and cli.
- composition, cli, __main__: may import anything internal (the composition root).
- the package's own __init__: nothing internal.

Only the composition root may import adapters. Core layers (everything but adapters and the
composition root) import no third-party module, so no concrete vendor adapter reaches core.
Imports under ``if TYPE_CHECKING`` count like any other.

Usage: python tools/check_boundaries.py [--root SRC] [--package NAME]
"""

import argparse
import ast
import graphlib
import sys
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

CORE = {"domain", "contracts", "configuration", "application"}
ROOT_MODULES = {"composition", "cli", "__main__"}
ALLOWED: dict[str, set[str]] = {
    "domain": {"domain"},
    "contracts": {"domain", "contracts"},
    "configuration": {"domain", "configuration"},
    "application": {"domain", "contracts", "configuration", "application"},
    "adapters": {"domain", "contracts", "configuration", "adapters"},
    "": set(),
}
# Standard library modules the pure domain may use. Everything else (os, pathlib, json,
# socket, subprocess, sqlite3, ...) is I/O or an encoding, which belongs to an adapter.
DOMAIN_STDLIB = {
    "__future__",
    "abc",
    "collections",
    "dataclasses",
    "datetime",
    "decimal",
    "enum",
    "functools",
    "itertools",
    "math",
    "operator",
    "re",
    "types",
    "typing",
    "uuid",
}


@dataclass(frozen=True, slots=True)
class Violation:
    module: str
    line: int
    message: str

    def __str__(self) -> str:
        return f"{self.module}:{self.line}: {self.message}"


def modules(root: Path, package: str) -> dict[str, Path]:
    found = {}
    for path in sorted((root / package).rglob("*.py")):
        parts = list(path.relative_to(root).with_suffix("").parts)
        if parts[-1] == "__init__":
            parts.pop()
        found[".".join(parts)] = path
    return found


def imported(name: str, path: Path, tree: ast.Module) -> Iterator[tuple[str, int]]:
    """Absolute names of every module that ``name`` imports, with the line."""
    is_package = path.name == "__init__.py"
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name, node.lineno
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = name.split(".")
                base = base if is_package else base[:-1]
                base = base[: len(base) - (node.level - 1)]
                prefix = ".".join(base)
                target = f"{prefix}.{node.module}" if node.module else prefix
            else:
                target = node.module or ""
            yield target, node.lineno
            for alias in node.names:  # `from pkg import module` imports pkg.module
                yield f"{target}.{alias.name}", node.lineno


def layer(module: str, package: str) -> str:
    parts = module.split(".")
    return parts[1] if len(parts) > 1 else ""


def check(root: Path, package: str) -> list[Violation]:
    found = modules(root, package)
    violations: list[Violation] = []
    graph: dict[str, set[str]] = {name: set() for name in found}
    for name, path in found.items():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        source = layer(name, package)
        for target, line in imported(name, path, tree):
            top = target.split(".")[0]
            if top == package:
                internal = target if target in found else target.rsplit(".", 1)[0]
                if internal not in found:
                    continue  # `from pkg.module import Name`: the module itself was yielded too
                if internal == name:
                    continue  # a package naming itself, as in `from pkg import module`
                graph[name].add(internal)
                destination = layer(internal, package)
                if source in ROOT_MODULES or (destination == "" and source != ""):
                    continue  # the composition root, or the package's own metadata
                if destination == "adapters" and source != "adapters":
                    violations.append(
                        Violation(name, line, f"only the composition root may import {internal}")
                    )
                elif destination in ROOT_MODULES or destination not in ALLOWED.get(source, set()):
                    violations.append(Violation(name, line, f"{source or package} may not import {internal}"))
            elif source in CORE and top not in sys.stdlib_module_names:
                violations.append(Violation(name, line, f"core module imports third-party {target}"))
            elif source == "domain" and top not in DOMAIN_STDLIB:
                violations.append(
                    Violation(name, line, f"the domain may not import {target}: no I/O in the domain")
                )
    try:
        graphlib.TopologicalSorter(graph).prepare()
    except graphlib.CycleError as error:
        cycle = " -> ".join(error.args[1])
        violations.append(Violation(error.args[1][0], 0, f"import cycle: {cycle}"))
    return sorted(set(violations), key=lambda v: (v.module, v.line, v.message))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent / "src")
    parser.add_argument("--package", default="yaknap")
    args = parser.parse_args(argv)
    if not (args.root / args.package / "__init__.py").is_file():
        print(f"check_boundaries: no package {args.package} under {args.root}", file=sys.stderr)
        return 2
    violations = check(args.root, args.package)
    for violation in violations:
        print(violation, file=sys.stderr)
    count = len(modules(args.root, args.package))
    print(f"check_boundaries: {count} modules, {len(violations)} violations")
    return 1 if violations else 0


if __name__ == "__main__":
    raise SystemExit(main())
