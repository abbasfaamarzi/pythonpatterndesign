"""Strategy pattern — interchangeable algorithms behind one interface."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Strategy(ABC):
    """Abstract strategy with an execute method."""

    @abstractmethod
    def execute(self, a: int, b: int) -> int:
        """Apply the strategy to two integers."""


class AddStrategy(Strategy):
    """Add two integers."""

    def execute(self, a: int, b: int) -> int:
        return a + b


class MultiplyStrategy(Strategy):
    """Multiply two integers."""

    def execute(self, a: int, b: int) -> int:
        return a * b


class Context:
    """Context using a pluggable strategy."""

    def __init__(self, strategy: Strategy) -> None:
        self._strategy = strategy

    def set_strategy(self, strategy: Strategy) -> None:
        self._strategy = strategy

    def execute(self, a: int, b: int) -> int:
        return self._strategy.execute(a, b)
