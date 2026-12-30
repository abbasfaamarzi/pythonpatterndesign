"""Prototype pattern — clone existing objects."""

from __future__ import annotations

import copy
from abc import ABC, abstractmethod
from typing import Any


class Prototype(ABC):
    """Abstract prototype with a clone method."""

    @abstractmethod
    def clone(self) -> Prototype: ...


class ConcretePrototype(Prototype):
    """Concrete prototype carrying arbitrary data."""

    def __init__(self, value: Any) -> None:
        self.value = value

    def clone(self, deep: bool = True) -> ConcretePrototype:
        """Return a copy; deep by default."""
        return copy.deepcopy(self) if deep else copy.copy(self)
