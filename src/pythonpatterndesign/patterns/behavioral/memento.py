"""Memento pattern — capture and restore an object's state."""

from __future__ import annotations

from typing import Any


class Memento:
    """Stores a snapshot of Originator's state."""

    def __init__(self, state: Any) -> None:
        self._state = state

    @property
    def state(self) -> Any:
        return self._state


class Originator:
    """Object whose state can be saved and restored."""

    def __init__(self) -> None:
        self._state: Any = ""

    @property
    def state(self) -> Any:
        return self._state

    @state.setter
    def state(self, value: Any) -> None:
        self._state = value

    def create_memento(self) -> Memento:
        return Memento(self._state)

    def restore(self, memento: Memento) -> None:
        self._state = memento.state


class Caretaker:
    """Keeps a stack of mementos for undo."""

    def __init__(self) -> None:
        self._history: list[Memento] = []

    def save(self, originator: Originator) -> None:
        self._history.append(originator.create_memento())

    def undo(self, originator: Originator) -> bool:
        if not self._history:
            return False
        originator.restore(self._history.pop())
        return True
