"""OS-related design patterns."""

from .adapter import PathAdapter
from .builder import PathBuilder
from .command import CommandHistory, CopyCommand, FileCommand, MoveCommand
from .cur import Cursor, ListCursor
from .facade import OSFacade
from .iterator import iter_files
from .observer import CallbackObserver, FileObserver, FileSubject
from .proxy import FileProxy
from .strategy import (
    PathStrategy,
    PosixPathStrategy,
    WindowsPathStrategy,
    get_default_strategy,
)

__all__ = [
    "AbstractCRUD",
    "CRUDRegistry",
    "CallbackObserver",
    "CommandHistory",
    "CopyCommand",
    "Cursor",
    "FileCommand",
    "FileObserver",
    "FileProxy",
    "FileSubject",
    "HTMLCrud",
    "JSONCrud",
    "ListCursor",
    "MoveCommand",
    "OSFacade",
    "PKLCrud",
    "PathAdapter",
    "PathBuilder",
    "PathStrategy",
    "PosixPathStrategy",
    "TXTCrud",
    "WindowsPathStrategy",
    "default_registry",
    "get_default_strategy",
    "iter_files",
]

# --- CRUD layer ---------------------------------------------------------
from .abstract_crud import AbstractCRUD
from .crud_registry import CRUDRegistry, default_registry
from .handlers import HTMLCrud, JSONCrud, PKLCrud, TXTCrud