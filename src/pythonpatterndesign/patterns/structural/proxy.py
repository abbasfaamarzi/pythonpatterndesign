"""Proxy pattern — surrogate that controls access to another object."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Subject(ABC):
    """Common interface for RealSubject and Proxy."""

    @abstractmethod
    def request(self) -> str:
        """Return the response."""


class RealSubject(Subject):
    """Real object performing the actual work."""

    def request(self) -> str:
        return "RealSubject: handling request"


class Proxy(Subject):
    """Proxy that controls access to a RealSubject."""

    def __init__(self, real: RealSubject, *, allowed: bool = True) -> None:
        self._real = real
        self._allowed = allowed
        self._cache: str | None = None

    def request(self) -> str:
        if not self._allowed:
            return "Proxy: access denied"
        if self._cache is None:
            self._cache = f"Proxy(cached): {self._real.request()}"
        return self._cache
