"""The reference fixture as local JSON files: a source that reads one and a sink that writes one.

Input is bounded and strict: a JSON array of objects with exactly the keys ``id`` and
``value``. Duplicate object keys, non-finite numbers and anything else outside that shape are
refused. Output is written once, to a path that must not exist yet.
"""

import json
import os
from collections.abc import Sequence
from pathlib import Path

from yaknap.domain.reference import InvalidInput, Item, ReferenceRequest, ReferenceResult

INPUT_LIMIT = 1 << 20  # bytes; the reference path is small and bounded


def _pairs(pairs: Sequence[tuple[str, object]]) -> dict[str, object]:
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        raise InvalidInput("an object repeats a key")
    return dict(pairs)


def _constant(name: str) -> object:
    raise InvalidInput(f"{name} is not a JSON number")


def decode_request(data: bytes) -> ReferenceRequest:
    """Decode reference input bytes into a request, or raise InvalidInput."""
    if len(data) > INPUT_LIMIT:
        raise InvalidInput(f"input is larger than {INPUT_LIMIT} bytes")
    try:
        text = data.decode("utf-8")
        document = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant)
    except UnicodeDecodeError:
        raise InvalidInput("input is not UTF-8") from None
    except json.JSONDecodeError as error:
        raise InvalidInput(f"input is not valid JSON: {error.msg}") from None
    except RecursionError:
        raise InvalidInput("input is nested too deeply") from None
    except ValueError:
        # An integer longer than the interpreter's digit limit; JSONDecodeError is caught above.
        raise InvalidInput("input has a number that is too long") from None
    if not isinstance(document, list):
        raise InvalidInput("input must be a JSON array")
    items = []
    for position, entry in enumerate(document):
        if not isinstance(entry, dict) or set(entry) != {"id", "value"}:
            raise InvalidInput(f"item {position} must be an object with exactly the keys id and value")
        identity, value = entry["id"], entry["value"]
        # bool is an int subclass; a JSON true or false is not a value.
        if type(identity) is not str or type(value) is not int:
            raise InvalidInput(f"item {position}: id must be a string and value an integer")
        items.append(Item(id=identity, value=value))
    return ReferenceRequest(items=tuple(items))


def encode_result(result: ReferenceResult) -> bytes:
    """The result as canonical JSON text: one array, sorted keys, a final newline."""
    document = [{"id": item.id, "value": item.value} for item in result.items]
    return (json.dumps(document, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


class JsonFileSource:
    """Reads the reference request from one local file."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def read(self) -> ReferenceRequest:
        with self._path.open("rb") as source:
            return decode_request(source.read(INPUT_LIMIT + 1))


class JsonFileSink:
    """Writes the reference result to one new local file; an existing path is never replaced."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def write(self, result: ReferenceResult) -> None:
        data = encode_result(result)
        descriptor = os.open(self._path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
        try:
            with os.fdopen(descriptor, "wb") as target:
                target.write(data)
        except BaseException:
            self._path.unlink(missing_ok=True)
            raise
