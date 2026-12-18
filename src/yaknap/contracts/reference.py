"""Ports of the reference path (provisional): a source, an operation and a result sink."""

from typing import Protocol

from yaknap.domain.reference import ReferenceRequest, ReferenceResult


class ReferenceSource(Protocol):
    """Supplies one reference request."""

    def read(self) -> ReferenceRequest: ...


class ReferenceOperation(Protocol):
    """Turns a reference request into a result."""

    def apply(self, request: ReferenceRequest) -> ReferenceResult: ...


class ReferenceSink(Protocol):
    """Records one reference result."""

    def write(self, result: ReferenceResult) -> None: ...
