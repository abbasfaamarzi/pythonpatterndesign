"""Proxy pattern — access-controlled file operations."""

from __future__ import annotations

from pathlib import Path


class FileProxy:
    """Proxy that guards write access to a file."""

    def __init__(self, path: str | Path, *, read_only: bool = True) -> None:
        self._path = Path(path)
        self._read_only = read_only

    def _require_writable(self) -> None:
        if self._read_only:
            raise PermissionError(f"write denied for {self._path}")

    def exists(self) -> bool:
        return self._path.exists()

    def read_text(self, encoding: str = "utf-8") -> str:
        return self._path.read_text(encoding=encoding)

    def write_text(self, content: str, encoding: str = "utf-8") -> None:
        self._require_writable()
        self._path.write_text(content, encoding=encoding)
