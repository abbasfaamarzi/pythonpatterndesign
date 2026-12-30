"""CRUD handler for JSON files."""

import json
from pathlib import Path
from typing import Any

from ..abstract_crud import AbstractCRUD


class JSONCrud(AbstractCRUD):
    """CRUD handler for JSON files."""

    extensions = (".json",)

    def _do_read(self, path: Path) -> Any:
        with path.open("r", encoding=self.encoding) as f:
            return json.load(f)

    def _do_write(self, path: Path, data: Any) -> None:
        with path.open("w", encoding=self.encoding) as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
