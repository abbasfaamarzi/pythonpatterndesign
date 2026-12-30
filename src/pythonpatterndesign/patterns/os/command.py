"""Command pattern — undoable file operations."""

from __future__ import annotations

import shutil
from abc import ABC, abstractmethod
from pathlib import Path


class FileCommand(ABC):
    """Abstract undoable file operation."""

    @abstractmethod
    def execute(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class CopyCommand(FileCommand):
    """Copy a file; undo removes the destination."""

    def __init__(self, src: Path, dst: Path) -> None:
        self._src = src
        self._dst = dst

    def execute(self) -> None:
        shutil.copy2(self._src, self._dst)

    def undo(self) -> None:
        if self._dst.exists():
            self._dst.unlink()


class MoveCommand(FileCommand):
    """Move a file; undo moves it back."""

    def __init__(self, src: Path, dst: Path) -> None:
        self._src = src
        self._dst = dst

    def execute(self) -> None:
        shutil.move(str(self._src), str(self._dst))

    def undo(self) -> None:
        if self._dst.exists():
            shutil.move(str(self._dst), str(self._src))


class CommandHistory:
    """Invoker that records executed commands for undo."""

    def __init__(self) -> None:
        self._done: list[FileCommand] = []

    def run(self, command: FileCommand) -> None:
        command.execute()
        self._done.append(command)

    def undo_last(self) -> None:
        if self._done:
            self._done.pop().undo()
