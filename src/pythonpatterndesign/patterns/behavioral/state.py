"""State pattern — object changes behavior when its state changes."""

from __future__ import annotations

from abc import ABC, abstractmethod


class State(ABC):
    """Abstract state with a handle method."""

    @abstractmethod
    def handle(self, context: Context) -> str:
        """Perform behavior and optionally transition the context."""


class ConcreteStateA(State):
    """State A — transitions context to B on handle."""

    def handle(self, context: Context) -> str:
        context.state = ConcreteStateB()
        return "A->B"


class ConcreteStateB(State):
    """State B — transitions context to A on handle."""

    def handle(self, context: Context) -> str:
        context.state = ConcreteStateA()
        return "B->A"


class Context:
    """Context holding current state and delegating work."""

    def __init__(self, state: State) -> None:
        self._state = state

    @property
    def state(self) -> State:
        return self._state

    @state.setter
    def state(self, value: State) -> None:
        self._state = value

    def request(self) -> str:
        return self._state.handle(self)
