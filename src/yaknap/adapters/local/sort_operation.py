"""The fake operation of the reference path: order the items by id.

It stands in for a bounded agent operation until #9 qualifies a real one.
"""

from yaknap.domain.reference import ReferenceRequest, ReferenceResult


class SortById:
    """Orders the request's items by id (code point order)."""

    def apply(self, request: ReferenceRequest) -> ReferenceResult:
        return ReferenceResult(items=tuple(sorted(request.items, key=lambda item: item.id)))
