"""Redux-like store — predictable state container."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

Reducer = Callable[[Any, dict[str, Any]], Any]
Subscriber = Callable[[], None]


class Store:
    """Redux-like store with reducers and subscribers.

    Example::

        def counter(state, action):
            if action["type"] == "inc":
                return state + 1
            return state

        store = Store(0, {"counter": counter})
        store.dispatch({"type": "inc"})
        assert store.state == 1
    """

    def __init__(
        self,
        initial_state: Any,
        reducers: dict[str, Reducer],
    ) -> None:
        self._state = initial_state
        self._reducers = dict(reducers)
        self._subscribers: list[Subscriber] = []

    @property
    def state(self) -> Any:
        return self._state

    def dispatch(self, action: dict[str, Any]) -> Any:
        """Apply action to all reducers; return new state."""
        state = self._state
        for reducer in self._reducers.values():
            state = reducer(state, action)
        if state != self._state:
            self._state = state
            for sub in list(self._subscribers):
                sub()
        return state

    def subscribe(self, callback: Subscriber) -> Callable[[], None]:
        """Register a subscriber; return an unsubscribe callable."""
        self._subscribers.append(callback)

        def _unsub() -> None:
            if callback in self._subscribers:
                self._subscribers.remove(callback)

        return _unsub
