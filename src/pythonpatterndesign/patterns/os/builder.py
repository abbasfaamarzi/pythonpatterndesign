"""Builder pattern — compose filesystem paths step by step."""

from __future__ import annotations

from pathlib import Path


class PathBuilder:
    """Fluent builder for filesystem paths."""

    def __init__(self, root: str | Path) -> None:
        self._parts: list[str] = [str(root)]

    def join(self, *parts: str) -> PathBuilder:
        self._parts.extend(parts)
        return self

    def with_suffix(self, suffix: str) -> PathBuilder:
        if suffix and not suffix.startswith("."):
            suffix = "." + suffix
        self._parts[-1] = self._parts[-1] + suffix
        return self

    def build(self) -> Path:
        return Path(*self._parts)