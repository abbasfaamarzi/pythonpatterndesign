"""Behavioral design patterns."""

from .chain import ConcreteHandlerA, ConcreteHandlerB, Handler
from .command import (
    Command,
    Invoker,
    Receiver,
    TurnOffCommand,
    TurnOnCommand,
)
from .event_bus import EventBus
from .interpreter import Add, Expression, Multiply, Number, Variable
from .iterator import ConcreteCollection, ConcreteIterator, IterableCollection
from .mediator import Component, ConcreteMediator, Mediator
from .memento import Caretaker, Memento, Originator
from .observer import ConcreteObserver, Observer, Subject
from .pipeline import Pipeline
from .redux_store import Store
from .sharedstate import Hook, SharedState
from .state import (
    ConcreteStateA,
    ConcreteStateB,
    State,
)
from .state import Context as StateContext
from .strategy import (
    AddStrategy,
    MultiplyStrategy,
    Strategy,
)
from .strategy import Context as StrategyContext
from .visitor import (
    ConcreteElementA,
    ConcreteElementB,
    ConcreteVisitor,
    Element,
    Visitor,
)

__all__ = [
    "Add",
    "AddStrategy",
    "Caretaker",
    "Command",
    "Component",
    "ConcreteCollection",
    "ConcreteElementA",
    "ConcreteElementB",
    "ConcreteHandlerA",
    "ConcreteHandlerB",
    "ConcreteIterator",
    "ConcreteMediator",
    "ConcreteObserver",
    "ConcreteStateA",
    "ConcreteStateB",
    "ConcreteVisitor",
    "Element",
    "EventBus",
    "Expression",
    "Handler",
    "Hook",
    "Invoker",
    "IterableCollection",
    "Mediator",
    "Memento",
    "Multiply",
    "MultiplyStrategy",
    "Number",
    "Observer",
    "Originator",
    "Pipeline",
    "Receiver",
    "SharedState",
    "State",
    "StateContext",
    "Store",
    "Strategy",
    "StrategyContext",
    "Subject",
    "TurnOffCommand",
    "TurnOnCommand",
    "Variable",
    "Visitor",
]
