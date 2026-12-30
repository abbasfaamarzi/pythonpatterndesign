"""Builder pattern — construct complex objects step by step."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Product:
    """The object being built."""

    def __init__(self) -> None:
        self.parts: list[str] = []

    def add(self, part: str) -> None:
        self.parts.append(part)

    def list_parts(self) -> str:
        return f"Product parts: {', '.join(self.parts)}"


class Builder(ABC):
    """Abstract builder."""

    @abstractmethod
    def reset(self) -> None: ...

    @abstractmethod
    def build_step_a(self) -> None: ...

    @abstractmethod
    def build_step_b(self) -> None: ...


class ConcreteBuilder(Builder):
    """Concrete builder."""

    def __init__(self) -> None:
        self._product = Product()

    def reset(self) -> None:
        self._product = Product()

    def build_step_a(self) -> None:
        self._product.add("PartA")

    def build_step_b(self) -> None:
        self._product.add("PartB")

    @property
    def product(self) -> Product:
        result = self._product
        self.reset()
        return result


class Director:
    """Director that drives the builder."""

    def __init__(self, builder: Builder) -> None:
        self._builder = builder

    def build_minimal(self) -> None:
        self._builder.build_step_a()

    def build_full(self) -> None:
        self._builder.build_step_a()
        self._builder.build_step_b()
