"""Facade pattern — simplify OS interactions."""

from __future__ import annotations

import os
from collections.abc import Iterator
from pathlib import Path


class OSFacade:
    """Thin facade over the os module for common operations."""

    @staticmethod
    def cwd() -> Path:
        return Path.cwd()

    @staticmethod
    def listdir(path: str | Path = ".") -> list[str]:
        return os.listdir(path)

    @staticmethod
    def exists(path: str | Path) -> bool:
        return os.path.exists(path)

    @staticmethod
    def walk(path: str | Path = ".") -> Iterator[tuple[str, list[str], list[str]]]:
        return os.walk(path)
