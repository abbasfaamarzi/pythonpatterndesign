"""Cursor pattern — lazy iteration over a sequence of resources."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class Cursor(ABC, Generic[T]):
    """Abstract cursor with forward iteration and reset."""

    @abstractmethod
    def next(self) -> T | None:
        """Return the next item, or None when exhausted."""

    @abstractmethod
    def has_next(self) -> bool:
        """Return True if another item can be read."""

    @abstractmethod
    def reset(self) -> None:
        """Rewind the cursor to its initial position."""

    def __iter__(self) -> Iterator[T]:
        while self.has_next():
            item = self.next()
            if item is not None:
                yield item


class ListCursor(Cursor[T]):
    """Concrete cursor backed by a Python list."""

    def __init__(self, items: list[T]) -> None:
        self._items = list(items)
        self._index = 0

    def has_next(self) -> bool:
        return self._index < len(self._items)

    def next(self) -> T | None:
        if not self.has_next():
            return None
        item = self._items[self._index]
        self._index += 1
        return item

    def reset(self) -> None:
        self._index = 0
