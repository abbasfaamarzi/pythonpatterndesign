"""Facade pattern — simplified interface to a complex subsystem."""

from __future__ import annotations


class SubsystemA:
    """First subsystem."""

    def operation_a(self) -> str:
        return "SubsystemA"


class SubsystemB:
    """Second subsystem."""

    def operation_b(self) -> str:
        return "SubsystemB"


class SubsystemC:
    """Third subsystem."""

    def operation_c(self) -> str:
        return "SubsystemC"


class Facade:
    """One-call facade over the three subsystems."""

    def __init__(self) -> None:
        self._a = SubsystemA()
        self._b = SubsystemB()
        self._c = SubsystemC()

    def operation(self) -> str:
        return (
            f"Facade -> {self._a.operation_a()} + "
            f"{self._b.operation_b()} + {self._c.operation_c()}"
        )
