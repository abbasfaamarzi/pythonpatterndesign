"""CRUD handler for pickle files."""

import pickle
from pathlib import Path
from typing import Any

from ..abstract_crud import AbstractCRUD


class PKLCrud(AbstractCRUD):
    """CRUD handler for pickle files."""

    extensions = (".pkl", ".pickle")

    def _do_read(self, path: Path) -> Any:
        with path.open("rb") as f:
            return pickle.load(f)

    def _do_write(self, path: Path, data: Any) -> None:
        with path.open("wb") as f:
            pickle.dump(data, f)
