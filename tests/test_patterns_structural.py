"""Tests for structural design patterns."""

from pythonpatterndesign.patterns.structural import (
    Abstraction,
    Adaptee,
    Adapter,
    Composite,
    ConcreteComponent,
    ConcreteDecoratorA,
    ConcreteDecoratorB,
    ConcreteImplementorA,
    ConcreteImplementorB,
    Decorator,
    FlyweightFactory,
    Leaf,
    Proxy,
    RealSubject,
    RefinedAbstraction,
)


class TestAdapter:
    def test_adapter_adapts_request(self):
        adapter = Adapter(Adaptee())
        assert adapter.request() == "adapter: adaptee-specific-behavior"


class TestBridge:
    def test_abstraction_with_impl_a(self):
        abs_ = Abstraction(ConcreteImplementorA())
        assert abs_.operation() == "Abstraction(ImplA)"

    def test_refined_with_impl_b(self):
        ref = RefinedAbstraction(ConcreteImplementorB())
        assert ref.operation() == "Refined(ImplB)"


class TestComposite:
    def test_leaf(self):
        assert Leaf("a").operation() == "a"

    def test_composite_with_children(self):
        root = Composite("root")
        root.add(Leaf("a"))
        root.add(Leaf("b"))
        assert root.operation() == "root[a, b]"

    def test_nested_composite(self):
        root = Composite("root")
        sub = Composite("sub")
        sub.add(Leaf("x"))
        root.add(sub)
        root.add(Leaf("y"))
        assert root.operation() == "root[sub[x], y]"

    def test_remove(self):
        root = Composite("root")
        leaf = Leaf("a")
        root.add(leaf)
        root.remove(leaf)
        assert root.operation() == "root[]"


class TestDecorator:
    def test_base_component(self):
        assert ConcreteComponent().operation() == "ConcreteComponent"

    def test_single_decorator(self):
        d = ConcreteDecoratorA(ConcreteComponent())
        assert d.operation() == "DecoratorA(ConcreteComponent)"

    def test_stacked_decorators(self):
        d = ConcreteDecoratorB(ConcreteDecoratorA(ConcreteComponent()))
        assert d.operation() == "DecoratorB(DecoratorA(ConcreteComponent))"

    def test_base_decorator_delegates(self):
        d = Decorator(ConcreteComponent())
        assert d.operation() == "ConcreteComponent"


class TestFlyweight:
    def test_factory_reuses_instances(self):
        factory = FlyweightFactory()
        a1 = factory.get("a")
        a2 = factory.get("a")
        b = factory.get("b")
        assert a1 is a2
        assert a1 is not b
        assert factory.count() == 2

    def test_operation_combines_states(self):
        factory = FlyweightFactory()
        fw = factory.get("shared")
        assert fw.operation("unique") == "Flyweight[shared] <- unique"


class TestProxy:
    def test_allowed_caches(self):
        proxy = Proxy(RealSubject(), allowed=True)
        first = proxy.request()
        second = proxy.request()
        assert first == "Proxy(cached): RealSubject: handling request"
        assert first is second

    def test_denied(self):
        proxy = Proxy(RealSubject(), allowed=False)
        assert proxy.request() == "Proxy: access denied"
