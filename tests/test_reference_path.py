"""The synthetic reference path: golden fixture, edge cases and malformed input."""

import json
import socket
from pathlib import Path

import pytest

from yaknap.adapters.local.json_file import INPUT_LIMIT, decode_request, encode_result
from yaknap.adapters.local.sort_operation import SortById
from yaknap.application.reference import run_reference
from yaknap.composition import run_local_reference
from yaknap.domain.reference import InvalidInput, Item, ReferenceRequest, ReferenceResult


def run(tmp_path: Path, document: str) -> object:
    source = tmp_path / "input.json"
    source.write_text(document, encoding="utf-8")
    output = tmp_path / "output.json"
    run_local_reference(source, output)
    return json.loads(output.read_text(encoding="utf-8"))


def test_the_golden_fixture_produces_the_expected_values(
    tmp_path: Path, reference_input: Path, reference_expected: Path
) -> None:
    output = tmp_path / "output.json"
    run_local_reference(reference_input, output)
    assert json.loads(output.read_bytes()) == json.loads(reference_expected.read_bytes())


def test_formatting_does_not_matter_only_parsed_values(tmp_path: Path) -> None:
    document = '[\n  { "value": 2, "id": "b" },\n  {"id": "a", "value": 1}\n]'
    assert run(tmp_path, document) == [{"id": "a", "value": 1}, {"id": "b", "value": 2}]


@pytest.mark.parametrize(
    ("document", "expected"),
    [
        ("[]", []),
        ('[{"id":"a","value":1},{"id":"b","value":2}]', [{"id": "a", "value": 1}, {"id": "b", "value": 2}]),
        (
            '[{"id":"c","value":-3},{"id":"b","value":0},{"id":"a","value":99999999999999999999}]',
            [{"id": "a", "value": 99999999999999999999}, {"id": "b", "value": 0}, {"id": "c", "value": -3}],
        ),
        ('[{"id":"é","value":1},{"id":"z","value":2}]', [{"id": "z", "value": 2}, {"id": "é", "value": 1}]),
    ],
    ids=["empty", "already-sorted", "reversed-with-large-and-negative", "code-point-order"],
)
def test_edge_cases(tmp_path: Path, document: str, expected: object) -> None:
    assert run(tmp_path, document) == expected


def test_the_output_is_deterministic(tmp_path: Path, reference_input: Path) -> None:
    first, second = tmp_path / "first.json", tmp_path / "second.json"
    run_local_reference(reference_input, first)
    run_local_reference(reference_input, second)
    assert first.read_bytes() == second.read_bytes() == b'[{"id":"a","value":1},{"id":"b","value":2}]\n'


@pytest.mark.parametrize(
    "document",
    [
        "",
        "not json",
        "[",
        '{"id":"a","value":1}',
        '"items"',
        "[1]",
        "[null]",
        '[{"id":"a"}]',
        '[{"value":1}]',
        '[{"id":"a","value":1,"extra":true}]',
        '[{"id":1,"value":1}]',
        '[{"id":"","value":1}]',
        '[{"id":"a","value":true}]',
        '[{"id":"a","value":1.5}]',
        '[{"id":"a","value":1.0}]',
        '[{"id":"a","value":"1"}]',
        '[{"id":"a","value":NaN}]',
        '[{"id":"a","value":Infinity}]',
        '[{"id":"a","value":1},{"id":"a","value":2}]',
        '[{"id":"a","id":"b","value":1}]',
    ],
)
def test_malformed_input_is_refused_and_writes_nothing(tmp_path: Path, document: str) -> None:
    with pytest.raises(InvalidInput):
        run(tmp_path, document)
    assert not (tmp_path / "output.json").exists()


def test_input_that_is_not_utf8_is_refused() -> None:
    with pytest.raises(InvalidInput, match="UTF-8"):
        decode_request(b'[{"id":"\xff","value":1}]')


def test_input_past_the_size_bound_is_refused(tmp_path: Path) -> None:
    source = tmp_path / "input.json"
    source.write_bytes(b"[" + b" " * INPUT_LIMIT + b"]")
    with pytest.raises(InvalidInput, match="larger than"):
        run_local_reference(source, tmp_path / "output.json")


def test_an_existing_output_is_never_replaced(tmp_path: Path, reference_input: Path) -> None:
    output = tmp_path / "output.json"
    output.write_text("keep", encoding="utf-8")
    with pytest.raises(FileExistsError):
        run_local_reference(reference_input, output)
    assert output.read_text(encoding="utf-8") == "keep"


class Recorder:
    def __init__(self) -> None:
        self.results: list[ReferenceResult] = []

    def write(self, result: ReferenceResult) -> None:
        self.results.append(result)


class FixedSource:
    def __init__(self, request: ReferenceRequest) -> None:
        self.request = request

    def read(self) -> ReferenceRequest:
        return self.request


class DroppingOperation:
    """A faulty operation: loses the last item."""

    def apply(self, request: ReferenceRequest) -> ReferenceResult:
        return SortById().apply(ReferenceRequest(items=request.items[:-1]))


def test_a_result_that_loses_an_item_has_no_effect() -> None:
    request = ReferenceRequest(items=(Item("b", 2), Item("a", 1)))
    sink = Recorder()
    with pytest.raises(InvalidInput, match="exactly the request's items"):
        run_reference(FixedSource(request), DroppingOperation(), sink)
    assert sink.results == []


def test_the_domain_refuses_an_unordered_result_or_duplicate_ids() -> None:
    with pytest.raises(InvalidInput, match="ordered"):
        ReferenceResult(items=(Item("b", 2), Item("a", 1)))
    with pytest.raises(InvalidInput, match="duplicate"):
        ReferenceRequest(items=(Item("a", 1), Item("a", 1)))


def test_encoding_is_canonical() -> None:
    result = ReferenceResult(items=(Item("a", 1), Item("é", 2)))
    assert encode_result(result) == '[{"id":"a","value":1},{"id":"é","value":2}]\n'.encode()


def test_the_network_guard_is_active() -> None:
    with pytest.raises(AssertionError, match="network"):
        socket.create_connection(("127.0.0.1", 9))
