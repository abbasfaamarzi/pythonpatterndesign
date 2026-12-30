"""Tests for behavioral GoF patterns."""

import pytest

from pythonpatterndesign.patterns.behavioral import (
    AddStrategy,
    ConcreteCollection,
    ConcreteHandlerA,
    ConcreteHandlerB,
    ConcreteObserver,
    ConcreteStateA,
    ConcreteStateB,
    Invoker,
    MultiplyStrategy,
    Receiver,
    StateContext,
    StrategyContext,
    Subject,
    TurnOffCommand,
    TurnOnCommand,
)


class TestChain:
    def test_handler_handles_own_request(self):
        h = ConcreteHandlerA()
        assert h.handle("A") == "HandlerA handled A"

    def test_chain_passes_to_next(self):
        h1 = ConcreteHandlerA()
        h2 = ConcreteHandlerB()
        h1.set_next(h2)
        assert h1.handle("B") == "HandlerB handled B"

    def test_no_handler_returns_none(self):
        h = ConcreteHandlerA()
        assert h.handle("X") is None

    def test_set_next_returns_handler_for_chaining(self):
        h1 = ConcreteHandlerA()
        h2 = ConcreteHandlerB()
        assert h1.set_next(h2) is h2


class TestCommand:
    def test_execute_turn_on(self):
        r = Receiver()
        TurnOnCommand(r).execute()
        assert r.state == "on"

    def test_undo_turn_on(self):
        r = Receiver()
        cmd = TurnOnCommand(r)
        cmd.execute()
        cmd.undo()
        assert r.state == "off"

    def test_turn_off_and_undo(self):
        r = Receiver()
        r.turn_on()
        cmd = TurnOffCommand(r)
        cmd.execute()
        assert r.state == "off"
        cmd.undo()
        assert r.state == "on"

    def test_invoker_executes(self):
        r = Receiver()
        inv = Invoker()
        inv.execute(TurnOnCommand(r))
        assert r.state == "on"

    def test_invoker_undo_last(self):
        r = Receiver()
        inv = Invoker()
        inv.execute(TurnOnCommand(r))
        inv.undo_last()
        assert r.state == "off"

    def test_invoker_empty_history_undo(self):
        inv = Invoker()
        inv.undo_last()  # should not raise


class TestIterator:
    def test_iterate_all(self):
        c = ConcreteCollection([1, 2, 3])
        assert list(c) == [1, 2, 3]

    def test_stop_iteration(self):
        c = ConcreteCollection([1])
        it = iter(c)
        assert next(it) == 1
        with pytest.raises(StopIteration):
            next(it)

    def test_empty_collection(self):
        c = ConcreteCollection([])
        assert list(c) == []

    def test_multiple_iterations(self):
        c = ConcreteCollection([1, 2])
        assert list(c) == [1, 2]
        assert list(c) == [1, 2]


class TestObserver:
    def test_attach_and_notify(self):
        s = Subject()
        obs = ConcreteObserver("o1")
        s.attach(obs)
        s.notify("hello")
        assert obs.messages == ["hello"]

    def test_multiple_observers(self):
        s = Subject()
        o1 = ConcreteObserver("o1")
        o2 = ConcreteObserver("o2")
        s.attach(o1)
        s.attach(o2)
        s.notify("hi")
        assert o1.messages == ["hi"]
        assert o2.messages == ["hi"]

    def test_detach_stops_notification(self):
        s = Subject()
        obs = ConcreteObserver("o")
        s.attach(obs)
        s.detach(obs)
        s.notify("x")
        assert obs.messages == []

    def test_detach_unknown_no_error(self):
        s = Subject()
        s.detach(ConcreteObserver("o"))


class TestState:
    def test_initial_state(self):
        ctx = StateContext(ConcreteStateA())
        assert isinstance(ctx.state, ConcreteStateA)

    def test_request_transitions_a_to_b(self):
        ctx = StateContext(ConcreteStateA())
        assert ctx.request() == "A->B"
        assert isinstance(ctx.state, ConcreteStateB)

    def test_multiple_requests(self):
        ctx = StateContext(ConcreteStateA())
        assert ctx.request() == "A->B"
        assert ctx.request() == "B->A"

    def test_manual_state_change(self):
        ctx = StateContext(ConcreteStateA())
        ctx.state = ConcreteStateB()
        assert isinstance(ctx.state, ConcreteStateB)


class TestStrategy:
    def test_add(self):
        ctx = StrategyContext(AddStrategy())
        assert ctx.execute(2, 3) == 5

    def test_multiply(self):
        ctx = StrategyContext(MultiplyStrategy())
        assert ctx.execute(2, 3) == 6

    def test_change_strategy(self):
        ctx = StrategyContext(AddStrategy())
        assert ctx.execute(2, 3) == 5
        ctx.set_strategy(MultiplyStrategy())
        assert ctx.execute(2, 3) == 6

    def test_context_delegates(self):
        ctx = StrategyContext(AddStrategy())
        assert ctx.execute(10, 20) == 30
