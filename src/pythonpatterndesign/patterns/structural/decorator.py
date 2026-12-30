"""Decorator pattern — attach additional behavior dynamically."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Component(ABC):
    """Base interface for decoratable objects."""

    @abstractmethod
    def operation(self) -> str:
        """Return the operation result."""


class ConcreteComponent(Component):
    """Default implementation of Component."""

    def operation(self) -> str:
        return "ConcreteComponent"


class Decorator(Component):
    """Base decorator wrapping another Component."""

    def __init__(self, component: Component) -> None:
        self._component = component

    def operation(self) -> str:
        return self._component.operation()


class ConcreteDecoratorA(Decorator):
    """Decorator that adds tag A."""

    def operation(self) -> str:
        return f"DecoratorA({self._component.operation()})"


class ConcreteDecoratorB(Decorator):
    """Decorator that adds tag B."""

    def operation(self) -> str:
        return f"DecoratorB({self._component.operation()})"
