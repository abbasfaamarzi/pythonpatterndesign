"""Pipeline / Middleware — chain transform steps."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

Step = Callable[[Any], Any]


class Pipeline:
    """Apply a sequence of steps to a value.

    Example::

        p = Pipeline()
        p.add(lambda x: x + 1).add(lambda x: x * 2)
        assert p.run(3) == 8
    """

    def __init__(self) -> None:
        self._steps: list[Step] = []

    def add(self, step: Step) -> Pipeline:
        self._steps.append(step)
        return self

    def run(self, value: Any) -> Any:
        result = value
        for step in self._steps:
            result = step(result)
        return result

    def __len__(self) -> int:
        return len(self._steps)
