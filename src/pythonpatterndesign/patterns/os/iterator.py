"""Iterator pattern — lazy directory traversal."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path


def iter_files(root: str | Path, *, recursive: bool = False) -> Iterator[Path]:
    """Yield file paths under root lazily, sorted by name."""
    root_path = Path(root)
    if not root_path.is_dir():
        return
    for entry in sorted(root_path.iterdir()):
        if entry.is_file():
            yield entry
        elif recursive and entry.is_dir():
            yield from iter_files(entry, recursive=True)
