"""Chain of Responsibility — pass a request along a chain of handlers."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Handler(ABC):
    """Abstract handler in the chain."""

    def __init__(self) -> None:
        self._next: Handler | None = None

    def set_next(self, handler: Handler) -> Handler:
        """Link the next handler and return it (for fluent chaining)."""
        self._next = handler
        return handler

    @abstractmethod
    def handle(self, request: str) -> str | None:
        """Handle the request, or delegate to the next handler."""


class ConcreteHandlerA(Handler):
    """Handles requests named 'A'; passes everything else on."""

    def handle(self, request: str) -> str | None:
        if request == "A":
            return "HandlerA handled A"
        if self._next is not None:
            return self._next.handle(request)
        return None


class ConcreteHandlerB(Handler):
    """Handles requests named 'B'; passes everything else on."""

    def handle(self, request: str) -> str | None:
        if request == "B":
            return "HandlerB handled B"
        if self._next is not None:
            return self._next.handle(request)
        return None
