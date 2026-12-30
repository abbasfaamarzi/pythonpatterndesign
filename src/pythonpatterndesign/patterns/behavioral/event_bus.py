"""Event Bus — publish/subscribe with topic routing."""

from __future__ import annotations

import threading
from collections.abc import Callable
from typing import Any

Callback = Callable[..., None]


class EventBus:
    """Thread-safe publish/subscribe bus.

    Example::

        bus = EventBus()
        bus.subscribe("user.created", lambda **kw: print(kw))
        bus.publish("user.created", id=1)
    """

    def __init__(self) -> None:
        self._subscribers: dict[str, list[Callback]] = {}
        self._lock = threading.RLock()

    def subscribe(self, topic: str, callback: Callback) -> None:
        with self._lock:
            self._subscribers.setdefault(topic, []).append(callback)

    def unsubscribe(self, topic: str, callback: Callback) -> None:
        with self._lock:
            callbacks = self._subscribers.get(topic)
            if callbacks and callback in callbacks:
                callbacks.remove(callback)

    def subscribe_once(self, topic: str, callback: Callback) -> None:
        def _wrapper(**kwargs: Any) -> None:
            self.unsubscribe(topic, _wrapper)
            callback(**kwargs)

        self.subscribe(topic, _wrapper)

    def publish(self, topic: str, **kwargs: Any) -> int:
        """Publish an event; return the number of subscribers notified."""
        with self._lock:
            callbacks = list(self._subscribers.get(topic, []))
        for callback in callbacks:
            callback(**kwargs)
        return len(callbacks)

    def has_subscribers(self, topic: str) -> bool:
        with self._lock:
            return bool(self._subscribers.get(topic))

    def clear(self, topic: str | None = None) -> None:
        with self._lock:
            if topic is None:
                self._subscribers.clear()
            else:
                self._subscribers.pop(topic, None)
