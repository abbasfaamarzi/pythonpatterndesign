"""Tests for remaining GoF patterns: Memento, Visitor, Mediator, Interpreter, Facade."""

from pythonpatterndesign.patterns.behavioral import (
    Add,
    Caretaker,
    Component,
    ConcreteElementA,
    ConcreteElementB,
    ConcreteMediator,
    ConcreteVisitor,
    Element,
    Memento,
    Multiply,
    Number,
    Originator,
    Variable,
)
from pythonpatterndesign.patterns.structural import (
    Facade,
    SubsystemA,
    SubsystemB,
    SubsystemC,
)


class TestMemento:
    def test_save_and_restore(self):
        o = Originator()
        c = Caretaker()
        o.state = "first"
        c.save(o)
        o.state = "second"
        assert o.state == "second"
        c.undo(o)
        assert o.state == "first"

    def test_multiple_snapshots(self):
        o = Originator()
        c = Caretaker()
        o.state = "s1"
        c.save(o)
        o.state = "s2"
        c.save(o)
        o.state = "s3"
        c.undo(o)
        assert o.state == "s2"
        c.undo(o)
        assert o.state == "s1"

    def test_undo_on_empty_history(self):
        o = Originator()
        c = Caretaker()
        assert c.undo(o) is False

    def test_memento_state_isolated(self):
        o = Originator()
        o.state = "x"
        m = o.create_memento()
        o.state = "y"
        assert m.state == "x"

    def test_memento_direct(self):
        m = Memento("state")
        assert m.state == "state"


class TestVisitor:
    def test_visit_element_a(self):
        v = ConcreteVisitor()
        assert ConcreteElementA().accept(v) == "Visited A (A)"

    def test_visit_element_b(self):
        v = ConcreteVisitor()
        assert ConcreteElementB().accept(v) == "Visited B (B)"

    def test_polymorphic_visit(self):
        v = ConcreteVisitor()
        elements: list[Element] = [ConcreteElementA(), ConcreteElementB()]
        results = [e.accept(v) for e in elements]
        assert results == ["Visited A (A)", "Visited B (B)"]


class TestMediator:
    def test_notify_records_event(self):
        m = ConcreteMediator()
        b = Component("btn")
        m.register(b)
        b.notify("click")
        assert m.log == [("btn", "click")]

    def test_multiple_components(self):
        m = ConcreteMediator()
        b = Component("btn")
        t = Component("txt")
        m.register(b)
        m.register(t)
        b.notify("click")
        t.notify("change")
        assert len(m.log) == 2

    def test_component_without_mediator(self):
        c = Component("orphan")
        c.notify("click")


class TestInterpreter:
    def test_number(self):
        assert Number(5).interpret({}) == 5

    def test_variable(self):
        assert Variable("x").interpret({"x": 10}) == 10

    def test_variable_missing(self):
        assert Variable("missing").interpret({}) == 0

    def test_add(self):
        assert Add(Number(3), Number(4)).interpret({}) == 7

    def test_multiply(self):
        assert Multiply(Number(3), Number(4)).interpret({}) == 12

    def test_nested_expression(self):
        assert Add(Multiply(Number(2), Number(3)), Number(4)).interpret({}) == 10

    def test_with_variables(self):
        assert Add(Variable("a"), Variable("b")).interpret({"a": 5, "b": 7}) == 12


class TestFacade:
    def test_facade_operation(self):
        assert Facade().operation() == "Facade -> SubsystemA + SubsystemB + SubsystemC"

    def test_subsystems_independent(self):
        assert SubsystemA().operation_a() == "SubsystemA"
        assert SubsystemB().operation_b() == "SubsystemB"
        assert SubsystemC().operation_c() == "SubsystemC"
