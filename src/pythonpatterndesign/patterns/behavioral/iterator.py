"""Iterator pattern — traverse a collection without exposing internals."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class IterableCollection(ABC, Generic[T]):
    """GoF Aggregate interface — any collection yielding an iterator."""

    @abstractmethod
    def __iter__(self) -> Iterator[T]: ...


class ConcreteIterator(Iterator[T]):
    """GoF Iterator — walks a list lazily."""

    def __init__(self, items: list[T]) -> None:
        self._items = items
        self._index = 0

    def __next__(self) -> T:
        if self._index >= len(self._items):
            raise StopIteration
        value = self._items[self._index]
        self._index += 1
        return value


class ConcreteCollection(IterableCollection[T]):
    """Concrete collection backed by a Python list."""

    def __init__(self, items: list[T]) -> None:
        self._items = list(items)

    def __iter__(self) -> Iterator[T]:
        return ConcreteIterator(self._items)
