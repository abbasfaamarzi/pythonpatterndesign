"""Visitor pattern — separate algorithms from object structure."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Visitor(ABC):
    """Abstract visitor."""

    @abstractmethod
    def visit_element_a(self, element: ConcreteElementA) -> str: ...

    @abstractmethod
    def visit_element_b(self, element: ConcreteElementB) -> str: ...


class Element(ABC):
    """Abstract element accepting a visitor."""

    @abstractmethod
    def accept(self, visitor: Visitor) -> str: ...


class ConcreteElementA(Element):
    """Concrete element A."""

    def accept(self, visitor: Visitor) -> str:
        return visitor.visit_element_a(self)

    def operation_a(self) -> str:
        return "A"


class ConcreteElementB(Element):
    """Concrete element B."""

    def accept(self, visitor: Visitor) -> str:
        return visitor.visit_element_b(self)

    def operation_b(self) -> str:
        return "B"


class ConcreteVisitor(Visitor):
    """Concrete visitor returning a string per element."""

    def visit_element_a(self, element: ConcreteElementA) -> str:
        return f"Visited A ({element.operation_a()})"

    def visit_element_b(self, element: ConcreteElementB) -> str:
        return f"Visited B ({element.operation_b()})"
