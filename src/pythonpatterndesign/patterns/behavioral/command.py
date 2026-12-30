"""Command pattern — encapsulate a request as an object with undo."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Command(ABC):
    """Abstract command with execute / undo."""

    @abstractmethod
    def execute(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class Receiver:
    """Receiver whose state is toggled by commands."""

    def __init__(self) -> None:
        self._state: str = "off"

    def turn_on(self) -> None:
        self._state = "on"

    def turn_off(self) -> None:
        self._state = "off"

    @property
    def state(self) -> str:
        return self._state


class TurnOnCommand(Command):
    """Turns the receiver on; undo turns it off."""

    def __init__(self, receiver: Receiver) -> None:
        self._receiver = receiver

    def execute(self) -> None:
        self._receiver.turn_on()

    def undo(self) -> None:
        self._receiver.turn_off()


class TurnOffCommand(Command):
    """Turns the receiver off; undo turns it on."""

    def __init__(self, receiver: Receiver) -> None:
        self._receiver = receiver

    def execute(self) -> None:
        self._receiver.turn_off()

    def undo(self) -> None:
        self._receiver.turn_on()


class Invoker:
    """Invoker that records executed commands for undo."""

    def __init__(self) -> None:
        self._history: list[Command] = []

    def execute(self, command: Command) -> None:
        command.execute()
        self._history.append(command)

    def undo_last(self) -> None:
        if self._history:
            self._history.pop().undo()
