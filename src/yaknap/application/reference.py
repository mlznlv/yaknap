"""The reference path: source, then operation, then a verified result, then the sink."""

from yaknap.contracts.reference import ReferenceOperation, ReferenceSink, ReferenceSource
from yaknap.domain.reference import InvalidInput, ReferenceResult


def run_reference(
    source: ReferenceSource, operation: ReferenceOperation, sink: ReferenceSink
) -> ReferenceResult:
    """Run the reference path once. The result is checked against the request before the
    sink sees it, so an operation that loses, adds or changes an item has no effect."""
    request = source.read()
    result = operation.apply(request)
    if not result.satisfies(request):
        raise InvalidInput("the operation's result does not contain exactly the request's items")
    sink.write(result)
    return result
