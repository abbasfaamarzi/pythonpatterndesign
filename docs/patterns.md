# Design Patterns Reference

Comprehensive reference for every pattern implemented in
`pythonpatterndesign.patterns`.

For a high-level overview, see the [README](../README.md).

---

## Creational

### Singleton

**One instance per class (subclass-aware).**

```python
from pythonpatterndesign.patterns.creational import Singleton

assert Singleton() is Singleton()
```

### Factory Method

**Subclasses choose which product to create.**

```python
from pythonpatterndesign.patterns.creational import ConcreteCreatorA

creator = ConcreteCreatorA()
assert creator.some_operation() == "Creator: ProductA"
```

### Abstract Factory

**Family of related products behind one factory.**

```python
from pythonpatterndesign.patterns.creational import WinFactory

factory = WinFactory()
assert factory.create_button().paint() == "Windows Button"
assert factory.create_checkbox().paint() == "Windows Checkbox"
```

### Builder

**Step-by-step construction; Director drives the builder.**

```python
from pythonpatterndesign.patterns.creational import ConcreteBuilder, Director

builder = ConcreteBuilder()
Director(builder).build_full()
assert builder.product.parts == ["PartA", "PartB"]
```

### Prototype

**Clone existing objects (shallow or deep).**

```python
from pythonpatterndesign.patterns.creational import ConcretePrototype

original = ConcretePrototype({"k": [1, 2]})
clone = original.clone(deep=True)
clone.value["k"].append(3)
assert original.value["k"] == [1, 2]  # isolated
```

### DI Container

**Register factories; resolve by name (transient or singleton).**

```python
from pythonpatterndesign.patterns.creational import Container

c = Container()
c.register("db", lambda: {"conn": True})
c.register("cfg", lambda: {"env": "prod"}, singleton=True)
assert c.resolve("db") == {"conn": True}
assert c.resolve("cfg") is c.resolve("cfg")
```

---

## Structural

### Adapter

**Convert one interface to another.**

```python
from pythonpatterndesign.patterns.structural import Adapter, Adaptee

assert Adapter(Adaptee()).request() == "adapter: adaptee-specific-behavior"
```

### Bridge

**Decouple abstraction from implementation.**

```python
from pythonpatterndesign.patterns.structural import (
    Abstraction,
    ConcreteImplementorA,
    ConcreteImplementorB,
    RefinedAbstraction,
)

assert Abstraction(ConcreteImplementorA()).operation() == "Abstraction(ImplA)"
assert RefinedAbstraction(ConcreteImplementorB()).operation() == "Refined(ImplB)"
```

### Composite

**Uniform treatment of leaf and composite.**

```python
from pythonpatterndesign.patterns.structural import Composite, Leaf

root = Composite("root")
root.add(Leaf("a"))
root.add(Leaf("b"))
assert root.operation() == "root[a, b]"
```

### Decorator

**Attach behavior dynamically.**

```python
from pythonpatterndesign.patterns.structural import (
    ConcreteComponent,
    ConcreteDecoratorA,
    ConcreteDecoratorB,
)

d = ConcreteDecoratorB(ConcreteDecoratorA(ConcreteComponent()))
assert d.operation() == "DecoratorB(DecoratorA(ConcreteComponent))"
```

### Facade

**Simplified interface over subsystems.**

```python
from pythonpatterndesign.patterns.structural import Facade

assert Facade().operation() == "Facade -> SubsystemA + SubsystemB + SubsystemC"
```

### Flyweight

**Share intrinsic state.**

```python
from pythonpatterndesign.patterns.structural import FlyweightFactory

factory = FlyweightFactory()
assert factory.get("a") is factory.get("a")
assert factory.count() == 1
```

### Proxy

**Surrogate with access control + caching.**

```python
from pythonpatterndesign.patterns.structural import Proxy, RealSubject

proxy = Proxy(RealSubject(), allowed=True)
assert proxy.request() == "Proxy(cached): RealSubject: handling request"
```

### Repository

**Abstract data access behind a collection-like API.**

```python
from pythonpatterndesign.patterns.structural import InMemoryRepository

repo = InMemoryRepository()
repo.save("a", 1)
assert repo.get("a") == 1
assert repo.delete("a") is True
```

---

## Behavioral — GoF

### Chain of Responsibility

**Pass a request along a chain of handlers.**

```python
from pythonpatterndesign.patterns.behavioral import (
    ConcreteHandlerA,
    ConcreteHandlerB,
)

h1 = ConcreteHandlerA()
h2 = ConcreteHandlerB()
h1.set_next(h2)
assert h1.handle("B") == "HandlerB handled B"
assert h1.handle("X") is None
```

### Command

**Encapsulate a request; support undo.**

```python
from pythonpatterndesign.patterns.behavioral import (
    Invoker,
    Receiver,
    TurnOnCommand,
)

r = Receiver()
inv = Invoker()
inv.execute(TurnOnCommand(r))
assert r.state == "on"
inv.undo_last()
assert r.state == "off"
```

### Interpreter

**Evaluate a tiny arithmetic language.**

```python
from pythonpatterndesign.patterns.behavioral import (
    Add,
    Multiply,
    Number,
    Variable,
)

expr = Add(Multiply(Number(2), Variable("x")), Number(4))
assert expr.interpret({"x": 3}) == 10
```

### Iterator

**Traverse a collection lazily.**

```python
from pythonpatterndesign.patterns.behavioral import ConcreteCollection

c = ConcreteCollection([1, 2, 3])
assert list(c) == [1, 2, 3]
```

### Mediator

**Centralize communication between components.**

```python
from pythonpatterndesign.patterns.behavioral import Component, ConcreteMediator

m = ConcreteMediator()
btn = Component("btn")
m.register(btn)
btn.notify("click")
assert m.log == [("btn", "click")]
```

### Memento

**Capture and restore state (undo).**

```python
from pythonpatterndesign.patterns.behavioral import Caretaker, Originator

o = Originator()
c = Caretaker()
o.state = "first"
c.save(o)
o.state = "second"
c.undo(o)
assert o.state == "first"
```

### Observer

**Notify subscribers on change.**

```python
from pythonpatterndesign.patterns.behavioral import ConcreteObserver, Subject

s = Subject()
obs = ConcreteObserver("o1")
s.attach(obs)
s.notify("hello")
assert obs.messages == ["hello"]
```

### State

**Behavior changes with state.**

```python
from pythonpatterndesign.patterns.behavioral import (
    ConcreteStateA,
    ConcreteStateB,
    StateContext,
)

ctx = StateContext(ConcreteStateA())
assert ctx.request() == "A->B"
assert isinstance(ctx.state, ConcreteStateB)
```

### Strategy

**Interchangeable algorithms behind one interface.**

```python
from pythonpatterndesign.patterns.behavioral import (
    AddStrategy,
    MultiplyStrategy,
    StrategyContext,
)

ctx = StrategyContext(AddStrategy())
assert ctx.execute(2, 3) == 5
ctx.set_strategy(MultiplyStrategy())
assert ctx.execute(2, 3) == 6
```

### Visitor

**Separate algorithms from object structure.**

```python
from pythonpatterndesign.patterns.behavioral import (
    ConcreteElementA,
    ConcreteVisitor,
)

assert ConcreteElementA().accept(ConcreteVisitor()) == "Visited A (A)"
```

---

## Behavioral — Modern

### SharedState

**Shared key-value store with lifecycle / event hooks.**

```python
from pythonpatterndesign.patterns.behavioral import Hook, SharedState

state = SharedState(initial={"count": 0})
state.on(Hook.ON_CHANGE, lambda key, old, new: print(f"{key}: {old} -> {new}"))
state.set("count", 1)   # prints "count: 0 -> 1"
state.start()           # fires ON_START
state.stop()            # fires ON_STOP
```

**Available hooks** (`Hook.<NAME>`):

| Category | Hooks |
|----------|-------|
| Lifecycle | `ON_START`, `ON_STOP`, `ON_PAUSE`, `ON_RESUME`, `ON_RESTART` |
| Focus | `ON_FOCUS`, `ON_BLUR` |
| Input | `ON_TOUCH`, `ON_CLICK`, `ON_KEY`, `ON_SCROLL`, `ON_HOVER` |
| Network | `ON_CONNECT`, `ON_DISCONNECT` |
| Data | `ON_CHANGE`, `ON_LOAD`, `ON_SAVE`, `ON_ERROR` |
| Mount | `ON_MOUNT`, `ON_UNMOUNT` |

**Named shared instances (singleton per name):**

```python
app_state = SharedState.shared("app")
```

### EventBus

**Publish/subscribe with topic routing.**

```python
from pythonpatterndesign.patterns.behavioral import EventBus

bus = EventBus()
bus.subscribe("user.created", lambda **kw: print(kw))
bus.publish("user.created", id=1)  # prints {'id': 1}
```

### Redux Store

**Predictable state container with reducers + subscribers.**

```python
from pythonpatterndesign.patterns.behavioral import Store

def counter(state, action):
    return state + 1 if action["type"] == "inc" else state

store = Store(0, {"c": counter})
store.subscribe(lambda: print("changed ->", store.state))
store.dispatch({"type": "inc"})
assert store.state == 1
```

### Pipeline

**Chain transform steps.**

```python
from pythonpatterndesign.patterns.behavioral import Pipeline

p = Pipeline().add(lambda x: x + 1).add(lambda x: x * 2)
assert p.run(3) == 8
```

---

## OS-specific (`patterns.os`)

| Pattern | Quick usage |
|---------|-------------|
| **Cursor** | `ListCursor([1, 2, 3])` — `next()`, `has_next()`, `reset()`, iterable |
| **Facade** | `OSFacade.cwd()`, `OSFacade.listdir()`, `OSFacade.exists()` |
| **Strategy** | `get_default_strategy()` — `PosixPathStrategy` or `WindowsPathStrategy` |
| **Adapter** | `PathAdapter("a/b/c")` — `.exists()`, `.name()`, `.children()` |
| **Proxy** | `FileProxy(path, read_only=True)` — `.read_text()`, `.write_text()` |
| **Observer** | `FileSubject` + `CallbackObserver` — attach/notify |
| **Iterator** | `iter_files(root, recursive=False)` |
| **Builder** | `PathBuilder("root").join("a", "b").with_suffix("txt").build()` |
| **Command** | `CopyCommand`, `MoveCommand` + `CommandHistory` |

Example:

```python
from pythonpatterndesign.patterns.os import PathBuilder, iter_files

path = PathBuilder("root").join("docs", "guide").with_suffix("md").build()
for f in iter_files("root", recursive=True):
    print(f)
```

---

## Testing

```bash
python -m pytest tests/ -q     # 171 tests
python -m mypy src/pythonpatterndesign/patterns
python -m ruff check src/pythonpatterndesign/patterns
```

## See also

- [README](../README.md) — quick start
- [Source code](../src/pythonpatterndesign/patterns/)
