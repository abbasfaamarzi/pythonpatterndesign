# pythonpatterndesign

A Python utility library implementing classic **GoF design patterns** and
modern patterns, with a clean, typed, tested API.

## Installation

```bash
pip install pythonpatterndesign
```

## Quick start

```python
from pythonpatterndesign.patterns.behavioral import SharedState, Hook
from pythonpatterndesign.patterns.creational import Singleton
from pythonpatterndesign.patterns.structural import Adapter, Adaptee

# SharedState with lifecycle hooks
state = SharedState(initial={"count": 0})
state.on(Hook.ON_CHANGE, lambda key, old, new: print(f"{key}: {old} -> {new}"))
state.set("count", 1)

# Singleton
assert Singleton() is Singleton()

# Adapter
assert Adapter(Adaptee()).request() == "adapter: adaptee-specific-behavior"
```

## Pattern catalog

### Creational

| Pattern | Import | Classes |
|---------|--------|---------|
| Singleton | `patterns.creational` | `Singleton` |
| Factory Method | `patterns.creational` | `Creator`, `Product`, `ConcreteProductA/B` |
| Abstract Factory | `patterns.creational` | `GUIFactory`, `WinFactory`, `MacFactory`, `Button`, `Checkbox` |
| Builder | `patterns.creational` | `Builder`, `ConcreteBuilder`, `Director`, `Product` |
| Prototype | `patterns.creational` | `Prototype`, `ConcretePrototype` |
| DI Container | `patterns.creational` | `Container` |

### Structural

| Pattern | Import | Classes |
|---------|--------|---------|
| Adapter | `patterns.structural` | `Target`, `Adaptee`, `Adapter` |
| Bridge | `patterns.structural` | `Abstraction`, `Implementor`, `ConcreteImplementorA/B` |
| Composite | `patterns.structural` | `Composite`, `Leaf` |
| Decorator | `patterns.structural` | `Decorator`, `ConcreteComponent`, `ConcreteDecoratorA/B` |
| Facade | `patterns.structural` | `Facade`, `SubsystemA/B/C` |
| Flyweight | `patterns.structural` | `Flyweight`, `FlyweightFactory` |
| Proxy | `patterns.structural` | `Subject`, `RealSubject`, `Proxy` |
| Repository | `patterns.structural` | `Repository`, `InMemoryRepository` |

### Behavioral — GoF

| Pattern | Import | Classes |
|---------|--------|---------|
| Chain of Responsibility | `patterns.behavioral` | `Handler`, `ConcreteHandlerA/B` |
| Command | `patterns.behavioral` | `Command`, `Receiver`, `Invoker`, `TurnOnCommand`, `TurnOffCommand` |
| Interpreter | `patterns.behavioral` | `Expression`, `Number`, `Variable`, `Add`, `Multiply` |
| Iterator | `patterns.behavioral` | `IterableCollection`, `ConcreteCollection`, `ConcreteIterator` |
| Mediator | `patterns.behavioral` | `Mediator`, `Component`, `ConcreteMediator` |
| Memento | `patterns.behavioral` | `Memento`, `Originator`, `Caretaker` |
| Observer | `patterns.behavioral` | `Observer`, `Subject`, `ConcreteObserver` |
| State | `patterns.behavioral` | `State`, `ConcreteStateA/B`, `StateContext` |
| Strategy | `patterns.behavioral` | `Strategy`, `AddStrategy`, `MultiplyStrategy`, `StrategyContext` |
| Visitor | `patterns.behavioral` | `Visitor`, `Element`, `ConcreteElementA/B`, `ConcreteVisitor` |

### Behavioral — Modern

| Pattern | Import | Classes |
|---------|--------|---------|
| SharedState | `patterns.behavioral` | `SharedState`, `Hook` (19 lifecycle hooks) |
| EventBus | `patterns.behavioral` | `EventBus` (Pub/Sub) |
| Redux Store | `patterns.behavioral` | `Store` (dispatch / reducers) |
| Pipeline | `patterns.behavioral` | `Pipeline` (middleware chain) |

### OS-specific (`patterns.os`)

| Pattern | Classes |
|---------|---------|
| Cursor | `Cursor`, `ListCursor` |
| Facade | `OSFacade` |
| Strategy | `PathStrategy`, `PosixPathStrategy`, `WindowsPathStrategy` |
| Adapter | `PathAdapter` |
| Proxy | `FileProxy` |
| Observer | `FileObserver`, `FileSubject`, `CallbackObserver` |
| Iterator | `iter_files` |
| Builder | `PathBuilder` |
| Command | `FileCommand`, `CopyCommand`, `MoveCommand`, `CommandHistory` |

## Documentation

Full reference with usage examples for every pattern:

- [docs/patterns.md](docs/patterns.md) — comprehensive pattern reference

## Development

```bash
git clone https://github.com/abbasfaamarzi/pythonpatterndesign.git
cd pythonpatterndesign
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
python -m ruff check src tests
python -m mypy src/pythonpatterndesign/patterns
python -m pytest
```

## Publishing a new release

```bash
git commit --allow-empty -m "chore(release): v0.1.0"
git push origin main
git tag v0.1.0
git push origin v0.1.0
```

The GitHub Actions workflow builds and publishes the package to PyPI via
Trusted Publishing (OIDC). No API token is required.

## License

MIT
