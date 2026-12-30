"""Mediator pattern — centralize communication between components."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Mediator(ABC):
    """Abstract mediator."""

    @abstractmethod
    def notify(self, sender: Component, event: str) -> None: ...


class Component:
    """Base component that talks through the mediator."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._mediator: Mediator | None = None

    def set_mediator(self, mediator: Mediator) -> None:
        self._mediator = mediator

    def notify(self, event: str) -> None:
        if self._mediator is not None:
            self._mediator.notify(self, event)


class ConcreteMediator(Mediator):
    """Mediator that logs every event."""

    def __init__(self) -> None:
        self._components: dict[str, Component] = {}
        self.log: list[tuple[str, str]] = []

    def register(self, component: Component) -> None:
        self._components[component.name] = component
        component.set_mediator(self)

    def notify(self, sender: Component, event: str) -> None:
        self.log.append((sender.name, event))
