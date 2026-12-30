"""Observer pattern — notify listeners on file events."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable
from pathlib import Path


class FileObserver(ABC):
    """Abstract observer for filesystem events."""

    @abstractmethod
    def on_change(self, path: Path, event: str) -> None: ...


class FileSubject:
    """Subject that broadcasts file events to attached observers."""

    def __init__(self) -> None:
        self._observers: list[FileObserver] = []

    def attach(self, observer: FileObserver) -> None:
        self._observers.append(observer)

    def detach(self, observer: FileObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, path: Path, event: str) -> None:
        for observer in list(self._observers):
            observer.on_change(path, event)


class CallbackObserver(FileObserver):
    """Observer that forwards events to a plain callable."""

    def __init__(self, callback: Callable[[Path, str], None]) -> None:
        self._callback = callback

    def on_change(self, path: Path, event: str) -> None:
        self._callback(path, event)
