"""SharedState pattern — shared key-value state with lifecycle / event hooks."""

from __future__ import annotations

import threading
from collections.abc import Callable
from typing import Any, ClassVar


class Hook:
    """Most common lifecycle / event hook names used across mobile, web and game apps."""

    # App / component lifecycle
    ON_START = "on_start"
    ON_STOP = "on_stop"
    ON_PAUSE = "on_pause"
    ON_RESUME = "on_resume"
    ON_RESTART = "on_restart"

    # Focus
    ON_FOCUS = "on_focus"
    ON_BLUR = "on_blur"

    # Input
    ON_TOUCH = "on_touch"
    ON_CLICK = "on_click"
    ON_KEY = "on_key"
    ON_SCROLL = "on_scroll"
    ON_HOVER = "on_hover"

    # Network
    ON_CONNECT = "on_connect"
    ON_DISCONNECT = "on_disconnect"

    # Data
    ON_CHANGE = "on_change"
    ON_LOAD = "on_load"
    ON_SAVE = "on_save"
    ON_ERROR = "on_error"

    # Component mount
    ON_MOUNT = "on_mount"
    ON_UNMOUNT = "on_unmount"


Callback = Callable[..., None]


class SharedState:
    """Shared key-value store with lifecycle / event hooks.

    Thread-safe: state mutations are guarded by an internal RLock.
    Callbacks are fired *outside* the lock to avoid deadlocks.

    Example::

        state = SharedState(initial={"count": 0})
        state.on(Hook.ON_START, lambda: print("started"))
        state.on(Hook.ON_CHANGE, lambda key, old, new: print(f"{key}: {old}->{new}"))

        state.start()           # prints "started"
        state.set("count", 1)   # prints "count: 0->1"
    """

    _shared_instances: ClassVar[dict[str, SharedState]] = {}

    def __init__(self, initial: dict[str, Any] | None = None) -> None:
        self._data: dict[str, Any] = dict(initial) if initial is not None else {}
        self._hooks: dict[str, list[Callback]] = {}
        self._lock = threading.RLock()

    @classmethod
    def shared(
        cls,
        name: str = "default",
        initial: dict[str, Any] | None = None,
    ) -> SharedState:
        """Get or create a named shared instance (singleton per name)."""
        if name not in cls._shared_instances:
            cls._shared_instances[name] = cls(initial)
        return cls._shared_instances[name]

    @classmethod
    def reset_shared(cls, name: str | None = None) -> None:
        """Remove shared instance(s) — mainly for tests."""
        if name is None:
            cls._shared_instances.clear()
        else:
            cls._shared_instances.pop(name, None)

    # ---- state operations -------------------------------------------------

    def get(self, key: str, default: Any = None) -> Any:
        with self._lock:
            return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        with self._lock:
            old = self._data.get(key)
            if old == value:
                return
            self._data[key] = value
        self.emit(Hook.ON_CHANGE, key=key, old=old, new=value)

    def update(self, values: dict[str, Any]) -> None:
        for key, value in values.items():
            self.set(key, value)

    def delete(self, key: str) -> None:
        with self._lock:
            if key not in self._data:
                return
            old = self._data.pop(key)
        self.emit(Hook.ON_CHANGE, key=key, old=old, new=None)

    def clear(self) -> None:
        with self._lock:
            old_keys = list(self._data.keys())
            self._data.clear()
        for key in old_keys:
            self.emit(Hook.ON_CHANGE, key=key, old=None, new=None)

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            return dict(self._data)

    def __contains__(self, key: str) -> bool:
        with self._lock:
            return key in self._data

    def __getitem__(self, key: str) -> Any:
        with self._lock:
            return self._data[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.set(key, value)

    def __len__(self) -> int:
        with self._lock:
            return len(self._data)

    def __repr__(self) -> str:
        return f"SharedState({self._data!r})"

    # ---- hook operations --------------------------------------------------

    def on(self, hook: str, callback: Callback) -> None:
        with self._lock:
            self._hooks.setdefault(hook, []).append(callback)

    def off(self, hook: str, callback: Callback) -> None:
        with self._lock:
            callbacks = self._hooks.get(hook)
            if callbacks and callback in callbacks:
                callbacks.remove(callback)

    def once(self, hook: str, callback: Callback) -> None:
        def _wrapper(**kwargs: Any) -> None:
            self.off(hook, _wrapper)
            callback(**kwargs)

        self.on(hook, _wrapper)

    def emit(self, hook: str, **kwargs: Any) -> None:
        with self._lock:
            callbacks = list(self._hooks.get(hook, []))
        for callback in callbacks:
            callback(**kwargs)

    def clear_hooks(self, hook: str | None = None) -> None:
        with self._lock:
            if hook is None:
                self._hooks.clear()
            else:
                self._hooks.pop(hook, None)

    def has_listeners(self, hook: str) -> bool:
        with self._lock:
            return bool(self._hooks.get(hook))

    # ---- lifecycle convenience --------------------------------------------

    def start(self) -> None:
        self.emit(Hook.ON_START)

    def stop(self) -> None:
        self.emit(Hook.ON_STOP)

    def pause(self) -> None:
        self.emit(Hook.ON_PAUSE)

    def resume(self) -> None:
        self.emit(Hook.ON_RESUME)

    def restart(self) -> None:
        self.emit(Hook.ON_RESTART)

    def focus(self) -> None:
        self.emit(Hook.ON_FOCUS)

    def blur(self) -> None:
        self.emit(Hook.ON_BLUR)

    # ---- input convenience ------------------------------------------------

    def touch(self, x: float, y: float) -> None:
        self.emit(Hook.ON_TOUCH, x=x, y=y)

    def click(self, x: float, y: float) -> None:
        self.emit(Hook.ON_CLICK, x=x, y=y)

    def key(self, key: str) -> None:
        self.emit(Hook.ON_KEY, key=key)

    def scroll(self, dx: float, dy: float) -> None:
        self.emit(Hook.ON_SCROLL, dx=dx, dy=dy)

    def hover(self, x: float, y: float) -> None:
        self.emit(Hook.ON_HOVER, x=x, y=y)

    # ---- network convenience ----------------------------------------------

    def connect(self, host: str = "") -> None:
        self.emit(Hook.ON_CONNECT, host=host)

    def disconnect(self, host: str = "") -> None:
        self.emit(Hook.ON_DISCONNECT, host=host)

    # ---- data convenience -------------------------------------------------

    def load(self, values: dict[str, Any] | None = None) -> None:
        if values:
            self.update(values)
        self.emit(Hook.ON_LOAD)

    def save(self) -> dict[str, Any]:
        snapshot = self.snapshot()
        self.emit(Hook.ON_SAVE, snapshot=snapshot)
        return snapshot

    def error(self, message: str, exception: Exception | None = None) -> None:
        self.emit(Hook.ON_ERROR, message=message, exception=exception)

    # ---- mount convenience ------------------------------------------------

    def mount(self) -> None:
        self.emit(Hook.ON_MOUNT)

    def unmount(self) -> None:
        self.emit(Hook.ON_UNMOUNT)
