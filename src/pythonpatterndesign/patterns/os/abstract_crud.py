"""
abstract_crud.py
----------------
Abstract CRUD layer for files.

This module defines a contract (interface) so that every file format
(JSON, TXT, PKL, HTML, ...) can implement Create/Read/Update/Delete
operations behind a single unified API.

Design patterns used:
- Abstract Base Class (ABC): defines the shared contract.
- Template Method: implements ``delete`` and helper methods once,
  while subclasses only provide the format-specific read/write logic.
- Strategy: each Handler is a strategy for its own file format.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class AbstractCRUD(ABC):
    """
    Abstract base class for CRUD operations on files.

    Each subclass is responsible for supporting one specific format
    (e.g. JSON or PKL) and must implement ``_do_read`` and ``_do_write``.
    The public methods (read/write/create/update/delete) are implemented
    here using the Template Method pattern so that shared logic
    (existence checks, path normalization, error handling) lives in one
    place.
    """

    #: File extension(s) supported by this handler.
    #: Example: ``(".json",)`` or ``(".txt", ".md")``
    extensions: tuple[str, ...] = ()

    #: Default encoding for text-based files.
    encoding: str = "utf-8"

    # ------------------------------------------------------------------ #
    # Abstract methods that every handler must implement
    # ------------------------------------------------------------------ #
    @abstractmethod
    def _do_read(self, path: Path) -> Any:
        """Actually read the content from the file. Implemented by subclasses."""
        raise NotImplementedError

    @abstractmethod
    def _do_write(self, path: Path, data: Any) -> None:
        """Actually write the content to the file. Implemented by subclasses."""
        raise NotImplementedError

    # ------------------------------------------------------------------ #
    # Helper methods (may be overridden if needed)
    # ------------------------------------------------------------------ #
    def _normalize(self, path: str | Path) -> Path:
        """Convert input to a Path object and validate its extension."""
        p = Path(path)
        if self.extensions and p.suffix.lower() not in self._lower_extensions():
            raise ValueError(
                f"File extension '{p.suffix}' is not supported by "
                f"{self.__class__.__name__}. Allowed extensions: {self.extensions}"
            )
        return p

    def _lower_extensions(self) -> tuple[str, ...]:
        return tuple(e.lower() for e in self.extensions)

    def supports(self, path: str | Path) -> bool:
        """Return True if this handler supports the given file extension."""
        return Path(path).suffix.lower() in self._lower_extensions()

    # ------------------------------------------------------------------ #
    # Public CRUD API (Template Method)
    # ------------------------------------------------------------------ #
    def create(self, path: str | Path, data: Any) -> None:
        """Create a new file. Raises FileExistsError if it already exists."""
        p = self._normalize(path)
        if p.exists():
            raise FileExistsError(f"File already exists: {p}")
        p.parent.mkdir(parents=True, exist_ok=True)
        self._do_write(p, data)

    def read(self, path: str | Path) -> Any:
        """Read the file content. Raises if the file does not exist."""
        p = self._normalize(path)
        if not p.exists():
            raise FileNotFoundError(f"File does not exist: {p}")
        return self._do_read(p)

    def update(self, path: str | Path, data: Any) -> None:
        """Update an existing file (full overwrite). Raises if missing."""
        p = self._normalize(path)
        if not p.exists():
            raise FileNotFoundError(f"File does not exist: {p}")
        self._do_write(p, data)

    def upsert(self, path: str | Path, data: Any) -> None:
        """Update if the file exists, otherwise create it."""
        p = self._normalize(path)
        if p.exists():
            self.update(p, data)
        else:
            self.create(p, data)

    def delete(self, path: str | Path) -> bool:
        """Delete the file. Returns True if removed, False if it was absent."""
        p = self._normalize(path)
        if p.exists():
            p.unlink()
            return True
        return False

    def exists(self, path: str | Path) -> bool:
        """Return True if the file exists."""
        return self._normalize(path).exists()

    # ------------------------------------------------------------------ #
    # Helper methods for subclasses
    # ------------------------------------------------------------------ #
    def _read_text(self, path: Path) -> str:
        return path.read_text(encoding=self.encoding)

    def _write_text(self, path: Path, text: str) -> None:
        path.write_text(text, encoding=self.encoding)

    def __repr__(self) -> str:  # pragma: no cover
        return f"<{self.__class__.__name__} extensions={self.extensions}>"
