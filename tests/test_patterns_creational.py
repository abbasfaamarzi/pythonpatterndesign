"""Tests for creational patterns."""

from pythonpatterndesign.patterns.creational import (
    ConcreteBuilder,
    ConcreteCreatorA,
    ConcreteCreatorB,
    ConcreteProductA,
    ConcreteProductB,
    ConcretePrototype,
    Director,
    MacFactory,
    Singleton,
    WinFactory,
)


class TestFactoryMethod:
    def test_creator_a(self):
        creator = ConcreteCreatorA()
        assert creator.some_operation() == "Creator: ProductA"

    def test_creator_b(self):
        creator = ConcreteCreatorB()
        assert creator.some_operation() == "Creator: ProductB"

    def test_factory_method_returns_product(self):
        assert isinstance(ConcreteCreatorA().factory_method(), ConcreteProductA)
        assert isinstance(ConcreteCreatorB().factory_method(), ConcreteProductB)

    def test_products_operations(self):
        assert ConcreteProductA().operation() == "ProductA"
        assert ConcreteProductB().operation() == "ProductB"


class TestAbstractFactory:
    def test_win_factory_button(self):
        assert WinFactory().create_button().paint() == "Windows Button"

    def test_win_factory_checkbox(self):
        assert WinFactory().create_checkbox().paint() == "Windows Checkbox"

    def test_mac_factory_button(self):
        assert MacFactory().create_button().paint() == "macOS Button"

    def test_mac_factory_checkbox(self):
        assert MacFactory().create_checkbox().paint() == "macOS Checkbox"

    def test_factories_return_strings(self):
        for factory in (WinFactory(), MacFactory()):
            assert isinstance(factory.create_button().paint(), str)
            assert isinstance(factory.create_checkbox().paint(), str)


class TestBuilder:
    def test_build_minimal(self):
        builder = ConcreteBuilder()
        director = Director(builder)
        director.build_minimal()
        assert builder.product.parts == ["PartA"]

    def test_build_full(self):
        builder = ConcreteBuilder()
        director = Director(builder)
        director.build_full()
        assert builder.product.parts == ["PartA", "PartB"]

    def test_product_resets_after_build(self):
        builder = ConcreteBuilder()
        director = Director(builder)
        director.build_minimal()
        first = builder.product
        second = builder.product
        assert first.parts == ["PartA"]
        assert second.parts == []

    def test_manual_construction(self):
        builder = ConcreteBuilder()
        builder.build_step_a()
        builder.build_step_b()
        assert builder.product.parts == ["PartA", "PartB"]

    def test_list_parts(self):
        builder = ConcreteBuilder()
        director = Director(builder)
        director.build_full()
        assert builder.product.list_parts() == "Product parts: PartA, PartB"

    def test_builder_can_build_multiple_times(self):
        builder = ConcreteBuilder()
        director = Director(builder)
        director.build_full()
        first = builder.product
        director.build_minimal()
        second = builder.product
        assert first.parts == ["PartA", "PartB"]
        assert second.parts == ["PartA"]


class TestPrototype:
    def test_clone_creates_new_instance(self):
        original = ConcretePrototype({"k": 1})
        clone = original.clone()
        assert clone is not original

    def test_clone_preserves_value(self):
        original = ConcretePrototype({"k": 1})
        clone = original.clone()
        assert clone.value == original.value

    def test_deep_clone_is_independent(self):
        original = ConcretePrototype({"k": [1, 2]})
        clone = original.clone(deep=True)
        clone.value["k"].append(3)
        assert original.value["k"] == [1, 2]

    def test_shallow_clone_shares_nested(self):
        original = ConcretePrototype({"k": [1, 2]})
        clone = original.clone(deep=False)
        clone.value["k"].append(3)
        assert original.value["k"] == [1, 2, 3]


class TestSingleton:
    def test_returns_same_instance(self):
        a = Singleton()
        b = Singleton()
        assert a is b

    def test_subclass_gets_own_instance(self):
        class MySingleton(Singleton):
            pass

        x = MySingleton()
        y = MySingleton()
        assert x is y
        assert x is not Singleton()

    def test_different_subclasses_are_distinct(self):
        class SubA(Singleton):
            pass

        class SubB(Singleton):
            pass

        assert SubA() is not SubB()
