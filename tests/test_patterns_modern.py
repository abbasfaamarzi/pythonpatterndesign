"""Tests for modern patterns: EventBus, Store, Pipeline, Container, Repository."""

import pytest

from pythonpatterndesign.patterns.behavioral import EventBus, Pipeline, Store
from pythonpatterndesign.patterns.creational import Container
from pythonpatterndesign.patterns.structural import InMemoryRepository, Repository


class TestEventBus:
    def test_subscribe_and_publish(self):
        bus = EventBus()
        events: list[dict] = []
        bus.subscribe("user.created", lambda **kw: events.append(kw))
        count = bus.publish("user.created", id=1)
        assert events == [{"id": 1}]
        assert count == 1

    def test_multiple_subscribers(self):
        bus = EventBus()
        events: list[str] = []
        bus.subscribe("t", lambda **kw: events.append("a"))
        bus.subscribe("t", lambda **kw: events.append("b"))
        assert bus.publish("t") == 2
        assert events == ["a", "b"]

    def test_unsubscribe(self):
        bus = EventBus()
        events: list[str] = []
        cb = lambda **kw: events.append("x")
        bus.subscribe("t", cb)
        bus.unsubscribe("t", cb)
        bus.publish("t")
        assert events == []

    def test_subscribe_once(self):
        bus = EventBus()
        events: list[int] = []
        bus.subscribe_once("t", lambda n: events.append(n))
        bus.publish("t", n=1)
        bus.publish("t", n=2)
        assert events == [1]

    def test_no_subscribers_returns_zero(self):
        assert EventBus().publish("unknown") == 0

    def test_has_subscribers(self):
        bus = EventBus()
        assert bus.has_subscribers("t") is False
        bus.subscribe("t", lambda **kw: None)
        assert bus.has_subscribers("t") is True

    def test_clear_all(self):
        bus = EventBus()
        bus.subscribe("a", lambda **kw: None)
        bus.clear()
        assert bus.publish("a") == 0


class TestReduxStore:
    def test_initial_state(self):
        store = Store(0, {"c": lambda s, a: s})
        assert store.state == 0

    def test_dispatch(self):
        def counter(state, action):
            if action["type"] == "inc":
                return state + 1
            return state

        store = Store(0, {"c": counter})
        store.dispatch({"type": "inc"})
        assert store.state == 1

    def test_subscribe_called_on_change(self):
        store = Store(0, {"c": lambda s, a: s + 1})
        calls: list[int] = []
        store.subscribe(lambda: calls.append(store.state))
        store.dispatch({"type": "any"})
        assert calls == [1]

    def test_subscribe_not_called_on_no_change(self):
        store = Store(0, {"c": lambda s, a: s})
        calls: list[int] = []
        store.subscribe(lambda: calls.append(1))
        store.dispatch({"type": "noop"})
        assert calls == []

    def test_unsubscribe(self):
        store = Store(0, {"c": lambda s, a: s + 1})
        calls: list[int] = []
        unsub = store.subscribe(lambda: calls.append(1))
        unsub()
        store.dispatch({"type": "x"})
        assert calls == []

    def test_multiple_reducers_chain(self):
        store = Store(
            0,
            {"inc": lambda s, a: s + 1, "double": lambda s, a: s * 2},
        )
        store.dispatch({"type": "x"})
        assert store.state == 2


class TestPipeline:
    def test_empty_pipeline_returns_input(self):
        assert Pipeline().run(5) == 5

    def test_single_step(self):
        p = Pipeline().add(lambda x: x + 1)
        assert p.run(3) == 4

    def test_multiple_steps(self):
        p = Pipeline().add(lambda x: x + 1).add(lambda x: x * 2)
        assert p.run(3) == 8

    def test_len(self):
        p = Pipeline().add(lambda x: x).add(lambda x: x)
        assert len(p) == 2


class TestContainer:
    def test_register_and_resolve(self):
        c = Container()
        c.register("db", lambda: {"conn": True})
        assert c.resolve("db") == {"conn": True}

    def test_transient_by_default(self):
        c = Container()
        c.register("x", lambda: object())
        assert c.resolve("x") is not c.resolve("x")

    def test_singleton(self):
        c = Container()
        c.register("x", lambda: object(), singleton=True)
        assert c.resolve("x") is c.resolve("x")

    def test_missing_raises(self):
        c = Container()
        with pytest.raises(KeyError):
            c.resolve("missing")

    def test_has(self):
        c = Container()
        assert c.has("x") is False
        c.register("x", lambda: 1)
        assert c.has("x") is True

    def test_resolve_with_args(self):
        c = Container()
        c.register("add", lambda a, b: a + b)
        assert c.resolve("add", 3, 4) == 7


class TestRepository:
    def test_save_and_get(self):
        r = InMemoryRepository()
        r.save("a", 1)
        assert r.get("a") == 1

    def test_get_missing(self):
        assert InMemoryRepository().get("x") is None

    def test_get_all(self):
        r = InMemoryRepository()
        r.save("a", 1)
        r.save("b", 2)
        assert sorted(r.get_all()) == [1, 2]

    def test_delete(self):
        r = InMemoryRepository()
        r.save("a", 1)
        assert r.delete("a") is True
        assert r.delete("a") is False

    def test_len(self):
        r = InMemoryRepository()
        r.save("a", 1)
        r.save("b", 2)
        assert len(r) == 2

    def test_is_repository(self):
        r = InMemoryRepository()
        assert isinstance(r, Repository)
