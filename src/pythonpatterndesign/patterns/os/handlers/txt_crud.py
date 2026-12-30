"""CRUD handler for plain-text files."""

from pathlib import Path
from typing import Any

from ..abstract_crud import AbstractCRUD


class TXTCrud(AbstractCRUD):
    """CRUD handler for plain-text files."""

    extensions = (".txt", ".md", ".log")

    def _do_read(self, path: Path) -> str:
        return self._read_text(path)

    def _do_write(self, path: Path, data: Any) -> None:
        self._write_text(path, str(data))
