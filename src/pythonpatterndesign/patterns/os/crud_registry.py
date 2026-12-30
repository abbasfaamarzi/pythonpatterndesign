"""Registry mapping file extensions to CRUD handlers."""

from pathlib import Path

from .abstract_crud import AbstractCRUD


class CRUDRegistry:
    """
    Registry of handlers keyed by file extension.

    This is a Strategy + Registry implementation: given a file path, it
    returns the appropriate handler.
    """

    def __init__(self) -> None:
        self._handlers: list[AbstractCRUD] = []

    def register(self, handler: AbstractCRUD) -> "CRUDRegistry":
        self._handlers.append(handler)
        return self

    def for_path(self, path: str | Path) -> AbstractCRUD:
        p = Path(path)
        for handler in self._handlers:
            if handler.supports(p):
                return handler
        raise ValueError(f"No handler registered for extension '{p.suffix}'.")

    def supported_extensions(self) -> tuple[str, ...]:
        exts: list[str] = []
        for h in self._handlers:
            exts.extend(h.extensions)
        return tuple(exts)


def default_registry() -> CRUDRegistry:
    """Register all built-in handlers."""
    from .handlers import HTMLCrud, JSONCrud, PKLCrud, TXTCrud

    reg = CRUDRegistry()
    reg.register(JSONCrud())
    reg.register(TXTCrud())
    reg.register(PKLCrud())
    reg.register(HTMLCrud())
    return reg
