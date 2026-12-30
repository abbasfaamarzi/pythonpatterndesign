"""Repository pattern — abstract data access behind a collection-like API."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Repository(ABC):
    """Abstract repository."""

    @abstractmethod
    def get(self, key: str) -> Any | None: ...

    @abstractmethod
    def get_all(self) -> list[Any]: ...

    @abstractmethod
    def save(self, key: str, value: Any) -> None: ...

    @abstractmethod
    def delete(self, key: str) -> bool: ...


class InMemoryRepository(Repository):
    """Dictionary-backed in-memory repository."""

    def __init__(self) -> None:
        self._items: dict[str, Any] = {}

    def get(self, key: str) -> Any | None:
        return self._items.get(key)

    def get_all(self) -> list[Any]:
        return list(self._items.values())

    def save(self, key: str, value: Any) -> None:
        self._items[key] = value

    def delete(self, key: str) -> bool:
        return self._items.pop(key, None) is not None

    def __len__(self) -> int:
        return len(self._items)
