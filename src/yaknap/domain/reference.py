"""The synthetic reference request and result (provisional).

The reference fixture is an ordered list of items, each an ``id`` and an integer ``value``.
The reference operation returns the same items ordered by ``id``. #8 to #12 reuse this
fixture as the first real request; this module defines only what that path needs.
"""

from dataclasses import dataclass


class InvalidInput(ValueError):
    """A request or result that violates the reference contract."""


@dataclass(frozen=True, slots=True)
class Item:
    """One reference item: a non-empty text identity and an integer value."""

    id: str
    value: int

    def __post_init__(self) -> None:
        if type(self.id) is not str or not self.id:
            raise InvalidInput("an item id must be a non-empty string")
        # bool is an int subclass; a JSON true or false is not a value.
        if type(self.value) is not int:
            raise InvalidInput(f"item {self.id!r}: value must be an integer")


def _unique(items: tuple[Item, ...]) -> tuple[Item, ...]:
    seen: set[str] = set()
    for item in items:
        if type(item) is not Item:
            raise InvalidInput("items must be reference items")
        if item.id in seen:
            raise InvalidInput(f"duplicate item id {item.id!r}")
        seen.add(item.id)
    return items


@dataclass(frozen=True, slots=True)
class ReferenceRequest:
    """The immutable input of the reference operation: items with unique ids, in source order."""

    items: tuple[Item, ...]

    def __post_init__(self) -> None:
        _unique(self.items)


@dataclass(frozen=True, slots=True)
class ReferenceResult:
    """The reference operation's outcome: the request's items ordered by id."""

    items: tuple[Item, ...]

    def __post_init__(self) -> None:
        _unique(self.items)
        ids = [item.id for item in self.items]
        if ids != sorted(ids):
            raise InvalidInput("result items must be ordered by id")

    def satisfies(self, request: ReferenceRequest) -> bool:
        """Whether this result is the reference outcome for ``request``: the same items, ordered."""
        return set(self.items) == set(request.items) and len(self.items) == len(request.items)
