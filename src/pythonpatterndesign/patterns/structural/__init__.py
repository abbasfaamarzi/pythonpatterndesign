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
from .facade import Facade, SubsystemA, SubsystemB, SubsystemC
from .flyweight import Flyweight, FlyweightFactory
from .proxy import Proxy, RealSubject, Subject
from .repository import InMemoryRepository, Repository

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
    "Facade",
    "Flyweight",
    "FlyweightFactory",
    "Implementor",
    "InMemoryRepository",
    "Leaf",
    "Proxy",
    "RealSubject",
    "RefinedAbstraction",
    "Repository",
    "Subject",
    "SubsystemA",
    "SubsystemB",
    "SubsystemC",
    "Target",
]
