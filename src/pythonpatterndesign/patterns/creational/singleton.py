"""Singleton pattern."""

from __future__ import annotations

from typing import Any, ClassVar


class Singleton:
    """Thread-unsafe singleton base. Override _instance per subclass."""

    _instances: ClassVar[dict[type, Any]] = {}

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        if cls not in cls._instances:
            cls._instances[cls] = super().__new__(cls)
        return cls._instances[cls]
