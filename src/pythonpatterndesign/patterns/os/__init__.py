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
    "CallbackObserver",
    "CommandHistory",
    "CopyCommand",
    "Cursor",
    "FileCommand",
    "FileObserver",
    "FileProxy",
    "FileSubject",
    "ListCursor",
    "MoveCommand",
    "OSFacade",
    "PathAdapter",
    "PathBuilder",
    "PathStrategy",
    "PosixPathStrategy",
    "WindowsPathStrategy",
    "get_default_strategy",
    "iter_files",
]
