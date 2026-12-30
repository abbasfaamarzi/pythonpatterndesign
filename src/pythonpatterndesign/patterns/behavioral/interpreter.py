"""Interpreter pattern — evaluate a tiny arithmetic language."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Expression(ABC):
    """Abstract expression."""

    @abstractmethod
    def interpret(self, context: dict[str, int]) -> int: ...


class Number(Expression):
    """Literal integer."""

    def __init__(self, value: int) -> None:
        self._value = value

    def interpret(self, context: dict[str, int]) -> int:
        return self._value


class Variable(Expression):
    """Named variable looked up in context (default 0)."""

    def __init__(self, name: str) -> None:
        self._name = name

    def interpret(self, context: dict[str, int]) -> int:
        return context.get(self._name, 0)


class Add(Expression):
    """Binary addition."""

    def __init__(self, left: Expression, right: Expression) -> None:
        self._left = left
        self._right = right

    def interpret(self, context: dict[str, int]) -> int:
        return self._left.interpret(context) + self._right.interpret(context)


class Multiply(Expression):
    """Binary multiplication."""

    def __init__(self, left: Expression, right: Expression) -> None:
        self._left = left
        self._right = right

    def interpret(self, context: dict[str, int]) -> int:
        return self._left.interpret(context) * self._right.interpret(context)
