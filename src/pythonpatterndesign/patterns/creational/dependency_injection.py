"""Dependency Injection — minimal DI container."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

Factory = Callable[..., Any]


class Container:
    """Registry of factories keyed by name.

    Example::

        c = Container()
        c.register("db", lambda: {"conn": True})
        db = c.resolve("db")
    """

    def __init__(self) -> None:
        self._factories: dict[str, Factory] = {}
        self._singletons: dict[str, Any] = {}
        self._singleton_flags: dict[str, bool] = {}

    def register(
        self,
        name: str,
        factory: Factory,
        *,
        singleton: bool = False,
    ) -> None:
        self._factories[name] = factory
        self._singleton_flags[name] = singleton
        if not singleton:
            self._singletons.pop(name, None)

    def resolve(self, name: str, *args: Any, **kwargs: Any) -> Any:
        if name not in self._factories:
            raise KeyError(f"no factory registered for {name!r}")
        if self._singleton_flags.get(name):
            if name not in self._singletons:
                self._singletons[name] = self._factories[name](*args, **kwargs)
            return self._singletons[name]
        return self._factories[name](*args, **kwargs)

    def has(self, name: str) -> bool:
        return name in self._factories
