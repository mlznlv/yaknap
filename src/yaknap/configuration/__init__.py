"""Versioned runtime configuration (provisional, schema version 1).

Parsing is pure: callers read the text. Unknown keys and unsupported versions are refused,
so a configuration written for a later contract never runs under this one.
"""

import tomllib
from dataclasses import dataclass

CONFIG_SCHEMA_VERSION = 1


class InvalidConfiguration(ValueError):
    """A configuration that does not match the supported schema."""


@dataclass(frozen=True, slots=True)
class RuntimeConfiguration:
    """What this version can configure: whether the runtime is requested to be active."""

    active: bool = False


INACTIVE = RuntimeConfiguration()


def parse(text: str) -> RuntimeConfiguration:
    """Parse configuration text (TOML) against schema version 1."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        raise InvalidConfiguration(f"not valid TOML: {error}") from None
    except RecursionError:
        raise InvalidConfiguration("nested too deeply") from None
    except ValueError:
        # An integer longer than the interpreter's digit limit; TOMLDecodeError is caught above.
        raise InvalidConfiguration("a number is too long") from None
    unknown = sorted(set(data) - {"config_version", "runtime"})
    if unknown:
        raise InvalidConfiguration(f"unknown top-level keys: {', '.join(unknown)}")
    version = data.get("config_version")
    if type(version) is not int:
        raise InvalidConfiguration("config_version must be an integer")
    if version != CONFIG_SCHEMA_VERSION:
        raise InvalidConfiguration(
            f"unsupported config_version {version}; this release reads {CONFIG_SCHEMA_VERSION}"
        )
    runtime = data.get("runtime", {})
    if not isinstance(runtime, dict):
        raise InvalidConfiguration("runtime must be a table")
    unknown = sorted(set(runtime) - {"active"})
    if unknown:
        raise InvalidConfiguration(f"unknown runtime keys: {', '.join(unknown)}")
    active = runtime.get("active", False)
    if type(active) is not bool:
        raise InvalidConfiguration("runtime.active must be true or false")
    return RuntimeConfiguration(active=active)
