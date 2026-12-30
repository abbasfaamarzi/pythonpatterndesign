"""Behavioral design patterns."""

from .chain import ConcreteHandlerA, ConcreteHandlerB, Handler
from .command import (
    Command,
    Invoker,
    Receiver,
    TurnOffCommand,
    TurnOnCommand,
)
from .iterator import ConcreteCollection, ConcreteIterator, IterableCollection
from .observer import ConcreteObserver, Observer, Subject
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

__all__ = [
    "AddStrategy",
    "Command",
    "ConcreteCollection",
    "ConcreteHandlerA",
    "ConcreteHandlerB",
    "ConcreteIterator",
    "ConcreteObserver",
    "ConcreteStateA",
    "ConcreteStateB",
    "Handler",
    "Hook",
    "Invoker",
    "IterableCollection",
    "MultiplyStrategy",
    "Observer",
    "Receiver",
    "SharedState",
    "State",
    "StateContext",
    "Strategy",
    "StrategyContext",
    "Subject",
    "TurnOffCommand",
    "TurnOnCommand",
]