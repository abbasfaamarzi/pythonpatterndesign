"""Flyweight pattern — share common state among many objects."""

from __future__ import annotations


class Flyweight:
    """Holds intrinsic (shared) state."""

    def __init__(self, shared: str) -> None:
        self._shared = shared

    def operation(self, unique: str) -> str:
        """Combine shared and unique state."""
        return f"Flyweight[{self._shared}] <- {unique}"


class FlyweightFactory:
    """Caches and reuses Flyweight instances."""

    def __init__(self) -> None:
        self._flyweights: dict[str, Flyweight] = {}

    def get(self, key: str) -> Flyweight:
        if key not in self._flyweights:
            self._flyweights[key] = Flyweight(key)
        return self._flyweights[key]

    def count(self) -> int:
        return len(self._flyweights)
