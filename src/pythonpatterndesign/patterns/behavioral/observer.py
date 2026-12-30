"""Observer pattern — notify subscribers when subject changes."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Observer(ABC):
    """Abstract observer."""

    @abstractmethod
    def update(self, message: str) -> None: ...


class Subject:
    """Subject that broadcasts messages to attached observers."""

    def __init__(self) -> None:
        self._observers: list[Observer] = []

    def attach(self, observer: Observer) -> None:
        self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, message: str) -> None:
        for observer in list(self._observers):
            observer.update(message)


class ConcreteObserver(Observer):
    """Observer that records every message it receives."""

    def __init__(self, name: str) -> None:
        self._name = name
        self.messages: list[str] = []

    def update(self, message: str) -> None:
        self.messages.append(message)
