"""Composite pattern — uniform treatment of leaf and composite."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Component(ABC):
    """Common interface for leaves and composites."""

    @abstractmethod
    def operation(self) -> str:
        """Return a string representation of the component."""


class Leaf(Component):
    """Leaf node — has no children."""

    def __init__(self, name: str) -> None:
        self._name = name

    def operation(self) -> str:
        return self._name


class Composite(Component):
    """Container holding child components."""

    def __init__(self, name: str) -> None:
        self._name = name
        self._children: list[Component] = []

    def add(self, child: Component) -> None:
        self._children.append(child)

    def remove(self, child: Component) -> None:
        if child in self._children:
            self._children.remove(child)

    def operation(self) -> str:
        parts = [child.operation() for child in self._children]
        return f"{self._name}[{', '.join(parts)}]"
