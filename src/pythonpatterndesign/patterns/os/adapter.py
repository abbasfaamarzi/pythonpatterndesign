"""Adapter pattern — unify os.path and pathlib APIs."""

from __future__ import annotations

import os
from pathlib import Path


class PathAdapter:
    """Adapter exposing one uniform API over os.path and pathlib.Path."""

    def __init__(self, raw: str) -> None:
        self._path = Path(raw)

    @property
    def path(self) -> Path:
        return self._path

    def exists(self) -> bool:
        return self._path.exists()

    def is_dir(self) -> bool:
        return self._path.is_dir()

    def name(self) -> str:
        return self._path.name

    def parent(self) -> PathAdapter:
        return PathAdapter(str(self._path.parent))

    def children(self) -> list[PathAdapter]:
        if not self.is_dir():
            return []
        return [PathAdapter(str(p)) for p in self._path.iterdir()]

    def as_os(self) -> str:
        return os.fspath(self._path)
