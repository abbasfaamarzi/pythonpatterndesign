"""Creational design patterns."""

from .builder import Builder, ConcreteBuilder, Director, Product
from .dependency_injection import Container
from .factory import (
    Button,
    Checkbox,
    ConcreteCreatorA,
    ConcreteCreatorB,
    ConcreteProductA,
    ConcreteProductB,
    Creator,
    GUIFactory,
    MacButton,
    MacCheckbox,
    MacFactory,
    WinButton,
    WinCheckbox,
    WinFactory,
)
from .factory import Product as FactoryProduct
from .prototype import ConcretePrototype, Prototype
from .singleton import Singleton

__all__ = [
    "Builder",
    "Button",
    "Checkbox",
    "ConcreteBuilder",
    "ConcreteCreatorA",
    "ConcreteCreatorB",
    "ConcreteProductA",
    "ConcreteProductB",
    "ConcretePrototype",
    "Container",
    "Creator",
    "Director",
    "FactoryProduct",
    "GUIFactory",
    "MacButton",
    "MacCheckbox",
    "MacFactory",
    "Product",
    "Prototype",
    "Singleton",
    "WinButton",
    "WinCheckbox",
    "WinFactory",
]
