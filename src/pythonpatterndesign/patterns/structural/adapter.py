"""Adapter pattern — convert one interface to another."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Target(ABC):
    """Interface expected by clients."""

    @abstractmethod
    def request(self) -> str:
        """Return the response."""


class Adaptee:
    """Existing class with an incompatible interface."""

    def specific_request(self) -> str:
        """Return the adaptee's native response."""
        return "adaptee-specific-behavior"


class Adapter(Target):
    """Adapts Adaptee to the Target interface."""

    def __init__(self, adaptee: Adaptee) -> None:
        self._adaptee = adaptee

    def request(self) -> str:
        result = self._adaptee.specific_request()
        return f"adapter: {result}"
