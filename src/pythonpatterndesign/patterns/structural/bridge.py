"""Bridge pattern — decouple abstraction from implementation."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Implementor(ABC):
    """Implementation-side interface."""

    @abstractmethod
    def operation_impl(self) -> str:
        """Return the implementation's output."""


class ConcreteImplementorA(Implementor):
    """First concrete implementation."""

    def operation_impl(self) -> str:
        return "ImplA"


class ConcreteImplementorB(Implementor):
    """Second concrete implementation."""

    def operation_impl(self) -> str:
        return "ImplB"


class Abstraction:
    """High-level interface delegating work to an Implementor."""

    def __init__(self, impl: Implementor) -> None:
        self._impl = impl

    def operation(self) -> str:
        return f"Abstraction({self._impl.operation_impl()})"


class RefinedAbstraction(Abstraction):
    """Extended abstraction with additional behavior."""

    def operation(self) -> str:
        return f"Refined({self._impl.operation_impl()})"
