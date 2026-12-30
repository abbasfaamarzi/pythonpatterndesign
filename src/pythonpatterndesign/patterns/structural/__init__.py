"""Structural design patterns."""

from .adapter import Adaptee, Adapter, Target
from .bridge import (
    Abstraction,
    ConcreteImplementorA,
    ConcreteImplementorB,
    Implementor,
    RefinedAbstraction,
)
from .composite import Composite, Leaf
from .decorator import (
    ConcreteComponent,
    ConcreteDecoratorA,
    ConcreteDecoratorB,
    Decorator,
)
from .flyweight import Flyweight, FlyweightFactory
from .proxy import Proxy, RealSubject, Subject

__all__ = [
    "Abstraction",
    "Adaptee",
    "Adapter",
    "Composite",
    "ConcreteComponent",
    "ConcreteDecoratorA",
    "ConcreteDecoratorB",
    "ConcreteImplementorA",
    "ConcreteImplementorB",
    "Decorator",
    "Flyweight",
    "FlyweightFactory",
    "Implementor",
    "Leaf",
    "Proxy",
    "RealSubject",
    "RefinedAbstraction",
    "Subject",
    "Target",
]

