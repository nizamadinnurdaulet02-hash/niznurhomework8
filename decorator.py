from abc import ABC, abstractmethod

# ====== Базовый интерфейс напитка ======
class Beverage(ABC):
    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def cost(self) -> float:
        pass


# ====== Конкретные напитки ======
class Espresso(Beverage):
    def get_description(self):
        return "Эспрессо"

    def cost(self):
        return 3.0


class Tea(Beverage):
    def get_description(self):
        return "Чай"

    def cost(self):
        return 2.0


class Latte(Beverage):
    def get_description(self):
        return "Латте"

    def cost(self):
        return 3.5


# ====== Абстрактный декоратор ======
class BeverageDecorator(Beverage):
    def __init__(self, beverage: Beverage):
        self._beverage = beverage

    @abstractmethod
    def get_description(self):
        pass


# ====== Конкретные декораторы ======
class Milk(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", молоко"

    def cost(self):
        return self._beverage.cost() + 0.5


class Sugar(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", сахар"

    def cost(self):
        return self._beverage.cost() + 0.2


class WhippedCream(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", сливки"

    def cost(self):
        return self._beverage.cost() + 0.7


class Syrup(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", сироп"

    def cost(self):
        return self._beverage.cost() + 0.6


# ====== Клиентский код ======
if __name__ == "__main__":
    beverage = Espresso()
    beverage = Milk(beverage)
    beverage = Sugar(beverage)
    beverage = WhippedCream(beverage)

    print("Ваш напиток:", beverage.get_description())
    print("Стоимость:", beverage.cost(), "₽")
