"""The composition root: the only module that chooses concrete adapters."""

from pathlib import Path

from yaknap.adapters.local.json_file import JsonFileSink, JsonFileSource
from yaknap.adapters.local.sort_operation import SortById
from yaknap.application.reference import run_reference
from yaknap.domain.reference import ReferenceResult


def run_local_reference(input_path: Path, output_path: Path) -> ReferenceResult:
    """Run the reference path with the local file source, the fake operation and the file sink."""
    return run_reference(JsonFileSource(input_path), SortById(), JsonFileSink(output_path))
