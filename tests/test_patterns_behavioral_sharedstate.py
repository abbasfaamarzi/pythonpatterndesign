"""Tests for behavioral patterns — SharedState."""

import threading

import pytest

from pythonpatterndesign.patterns.behavioral import Hook, SharedState


@pytest.fixture(autouse=True)
def _reset_shared():
    SharedState.reset_shared()
    yield
    SharedState.reset_shared()


class TestStateOperations:
    def test_get_set(self):
        s = SharedState()
        s.set("x", 1)
        assert s.get("x") == 1

    def test_get_default(self):
        s = SharedState()
        assert s.get("missing", "fallback") == "fallback"

    def test_update(self):
        s = SharedState()
        s.update({"a": 1, "b": 2})
        assert s.snapshot() == {"a": 1, "b": 2}

    def test_delete(self):
        s = SharedState(initial={"x": 1})
        s.delete("x")
        assert "x" not in s

    def test_delete_missing_no_emit(self):
        s = SharedState()
        called: list[dict] = []
        s.on(Hook.ON_CHANGE, lambda **kw: called.append(kw))
        s.delete("missing")
        assert called == []

    def test_clear(self):
        s = SharedState(initial={"a": 1, "b": 2})
        s.clear()
        assert s.snapshot() == {}

    def test_initial(self):
        s = SharedState(initial={"x": 1})
        assert s.get("x") == 1

    def test_snapshot_is_copy(self):
        s = SharedState(initial={"x": 1})
        snap = s.snapshot()
        snap["x"] = 999
        assert s.get("x") == 1

    def test_subscript_and_contains(self):
        s = SharedState()
        s["x"] = 1
        assert s["x"] == 1
        assert "x" in s


class TestHookSubscription:
    def test_on_change_fires(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_CHANGE, lambda key, old, new: events.append((key, old, new)))
        s.set("x", 1)
        assert events == [("x", None, 1)]

    def test_on_change_no_fire_on_same_value(self):
        s = SharedState(initial={"x": 1})
        events = []
        s.on(Hook.ON_CHANGE, lambda **kw: events.append(kw))
        s.set("x", 1)
        assert events == []

    def test_off(self):
        s = SharedState()
        events = []
        cb = lambda **kw: events.append(kw)
        s.on(Hook.ON_CHANGE, cb)
        s.off(Hook.ON_CHANGE, cb)
        s.set("x", 1)
        assert events == []

    def test_once(self):
        s = SharedState()
        events = []
        s.once(Hook.ON_CHANGE, lambda **kw: events.append(kw))
        s.set("x", 1)
        s.set("x", 2)
        assert len(events) == 1

    def test_clear_hooks(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_CHANGE, lambda **kw: events.append(kw))
        s.clear_hooks()
        s.set("x", 1)
        assert events == []

    def test_has_listeners(self):
        s = SharedState()
        assert not s.has_listeners(Hook.ON_START)
        s.on(Hook.ON_START, lambda: None)
        assert s.has_listeners(Hook.ON_START)

    def test_hook_and_string_are_equivalent(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_START, lambda: events.append("fired"))
        s.emit("on_start")
        assert events == ["fired"]


class TestLifecycleHooks:
    def test_start(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_START, lambda: events.append("started"))
        s.start()
        assert events == ["started"]

    def test_stop(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_STOP, lambda: events.append("stopped"))
        s.stop()
        assert events == ["stopped"]

    def test_pause(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_PAUSE, lambda: events.append("paused"))
        s.pause()
        assert events == ["paused"]

    def test_resume(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_RESUME, lambda: events.append("resumed"))
        s.resume()
        assert events == ["resumed"]

    def test_restart(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_RESTART, lambda: events.append("restarted"))
        s.restart()
        assert events == ["restarted"]

    def test_focus_blur(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_FOCUS, lambda: events.append("focus"))
        s.on(Hook.ON_BLUR, lambda: events.append("blur"))
        s.focus()
        s.blur()
        assert events == ["focus", "blur"]


class TestInputHooks:
    def test_touch(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_TOUCH, lambda x, y: events.append((x, y)))
        s.touch(10, 20)
        assert events == [(10, 20)]

    def test_click(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_CLICK, lambda x, y: events.append((x, y)))
        s.click(5, 7)
        assert events == [(5, 7)]

    def test_key(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_KEY, lambda key: events.append(key))
        s.key("Enter")
        assert events == ["Enter"]

    def test_scroll_and_hover(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_SCROLL, lambda dx, dy: events.append(("scroll", dx, dy)))
        s.on(Hook.ON_HOVER, lambda x, y: events.append(("hover", x, y)))
        s.scroll(1, 2)
        s.hover(3, 4)
        assert events == [("scroll", 1, 2), ("hover", 3, 4)]


class TestNetworkHooks:
    def test_connect_disconnect(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_CONNECT, lambda host: events.append(("connect", host)))
        s.on(Hook.ON_DISCONNECT, lambda host: events.append(("disconnect", host)))
        s.connect("example.com")
        s.disconnect("example.com")
        assert events == [("connect", "example.com"), ("disconnect", "example.com")]


class TestDataHooks:
    def test_load(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_LOAD, lambda: events.append("loaded"))
        s.load({"x": 1})
        assert s.get("x") == 1
        assert events == ["loaded"]

    def test_save(self):
        s = SharedState(initial={"x": 1})
        events = []
        s.on(Hook.ON_SAVE, lambda snapshot: events.append(snapshot))
        snap = s.save()
        assert snap == {"x": 1}
        assert events == [{"x": 1}]

    def test_error(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_ERROR, lambda message, exception: events.append((message, exception)))
        s.error("boom", RuntimeError("x"))
        assert len(events) == 1
        assert events[0][0] == "boom"


class TestMountHooks:
    def test_mount_unmount(self):
        s = SharedState()
        events = []
        s.on(Hook.ON_MOUNT, lambda: events.append("mount"))
        s.on(Hook.ON_UNMOUNT, lambda: events.append("unmount"))
        s.mount()
        s.unmount()
        assert events == ["mount", "unmount"]


class TestSharedRegistry:
    def test_shared_singleton(self):
        s1 = SharedState.shared("test")
        s2 = SharedState.shared("test")
        assert s1 is s2

    def test_shared_different_names(self):
        s1 = SharedState.shared("a")
        s2 = SharedState.shared("b")
        assert s1 is not s2


class TestCustomHooks:
    def test_custom_hook_name(self):
        s = SharedState()
        events = []
        s.on("on_custom_event", lambda **kw: events.append(kw))
        s.emit("on_custom_event", foo="bar")
        assert events == [{"foo": "bar"}]


class TestThreadSafety:
    def test_concurrent_writes(self):
        s = SharedState()

        def writer(n: int) -> None:
            for i in range(50):
                s.set(f"k{n}_{i}", i)

        threads = [threading.Thread(target=writer, args=(t,)) for t in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        assert len(s) == 200
