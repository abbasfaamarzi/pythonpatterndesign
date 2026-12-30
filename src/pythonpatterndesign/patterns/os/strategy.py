"""Strategy pattern — pluggable OS-specific path behavior."""

from __future__ import annotations

import os
from abc import ABC, abstractmethod

_WIN_SEP = "\\"


class PathStrategy(ABC):
    """Abstract path-handling strategy."""

    @abstractmethod
    def join(self, *parts: str) -> str:
        """Join path components."""

    @abstractmethod
    def sep(self) -> str:
        """Return the path separator."""

    @abstractmethod
    def split(self, path: str) -> list[str]:
        """Split a path into components."""


class PosixPathStrategy(PathStrategy):
    """POSIX path strategy (forward slashes)."""

    def join(self, *parts: str) -> str:
        return "/".join(p.strip("/") for p in parts if p)

    def sep(self) -> str:
        return "/"

    def split(self, path: str) -> list[str]:
        return [p for p in path.split("/") if p]


class WindowsPathStrategy(PathStrategy):
    """Windows path strategy (backslashes)."""

    def join(self, *parts: str) -> str:
        return _WIN_SEP.join(p.strip(_WIN_SEP) for p in parts if p)

    def sep(self) -> str:
        return _WIN_SEP

    def split(self, path: str) -> list[str]:
        return [p for p in path.split(_WIN_SEP) if p]


def get_default_strategy() -> PathStrategy:
    """Return the strategy matching the running OS."""
    return WindowsPathStrategy() if os.name == "nt" else PosixPathStrategy()
