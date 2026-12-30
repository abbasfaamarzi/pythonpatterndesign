"""Factory Method and Abstract Factory patterns."""

from __future__ import annotations

from abc import ABC, abstractmethod

# ---- Factory Method --------------------------------------------------------


class Product(ABC):
    """Abstract product."""

    @abstractmethod
    def operation(self) -> str: ...


class ConcreteProductA(Product):
    """Concrete product A."""

    def operation(self) -> str:
        return "ProductA"


class ConcreteProductB(Product):
    """Concrete product B."""

    def operation(self) -> str:
        return "ProductB"


class Creator(ABC):
    """Abstract creator (Factory Method)."""

    @abstractmethod
    def factory_method(self) -> Product: ...

    def some_operation(self) -> str:
        product = self.factory_method()
        return f"Creator: {product.operation()}"


class ConcreteCreatorA(Creator):
    """Creates ConcreteProductA."""

    def factory_method(self) -> Product:
        return ConcreteProductA()


class ConcreteCreatorB(Creator):
    """Creates ConcreteProductB."""

    def factory_method(self) -> Product:
        return ConcreteProductB()


# ---- Abstract Factory ------------------------------------------------------


class Button(ABC):
    """Abstract UI button."""

    @abstractmethod
    def paint(self) -> str: ...


class Checkbox(ABC):
    """Abstract UI checkbox."""

    @abstractmethod
    def paint(self) -> str: ...


class GUIFactory(ABC):
    """Abstract UI factory."""

    @abstractmethod
    def create_button(self) -> Button: ...

    @abstractmethod
    def create_checkbox(self) -> Checkbox: ...


class WinButton(Button):
    """Windows-style button."""

    def paint(self) -> str:
        return "Windows Button"


class MacButton(Button):
    """macOS-style button."""

    def paint(self) -> str:
        return "macOS Button"


class WinCheckbox(Checkbox):
    """Windows-style checkbox."""

    def paint(self) -> str:
        return "Windows Checkbox"


class MacCheckbox(Checkbox):
    """macOS-style checkbox."""

    def paint(self) -> str:
        return "macOS Checkbox"


class WinFactory(GUIFactory):
    """Windows UI factory."""

    def create_button(self) -> Button:
        return WinButton()

    def create_checkbox(self) -> Checkbox:
        return WinCheckbox()


class MacFactory(GUIFactory):
    """macOS UI factory."""

    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()
