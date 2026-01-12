"""SOLID Principles - Simple Example"""

from abc import ABC, abstractmethod
from typing import List


# ===== Notification Interface (ISP) =====
class Notifier(ABC):
    """Notification interface"""

    @abstractmethod
    def send(self, message: str) -> None:
        pass


# ===== Product Interface (LSP) =====
class Product(ABC):
    """Product interface"""

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_price(self) -> float:
        pass


# ===== Persistence Interface (DIP) =====
class Storage(ABC):
    """Storage interface"""

    @abstractmethod
    def save(self, product: Product) -> None:
        pass


# ===== Notifications =====
class EmailNotifier(Notifier):
    def send(self, message: str) -> None:
        print(f"[EMAIL] {message}")


class SmsNotifier(Notifier):
    def send(self, message: str) -> None:
        print(f"[SMS] {message}")


# ===== Products =====
class SimpleProduct(Product):
    """Simple product"""

    def __init__(self, name: str, price: float):
        self._name = name
        self._price = price

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> float:
        return self._price


class DiscountedProduct(Product):
    """Product with discount"""

    def __init__(self, name: str, price: float, discount_percent: float):
        self._name = name
        self._price = price
        self._discount_percent = discount_percent

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> float:
        return self._price * (1 - self._discount_percent / 100)


# ===== Storage Implementations =====
class DatabaseStorage(Storage):
    def save(self, product: Product) -> None:
        print(f"[DB] Saving product: {product.get_name()}")


class CsvStorage(Storage):
    def save(self, product: Product) -> None:
        print(f"[CSV] Saving product: {product.get_name()}")


# ===== Order (SRP) =====
class Order:
    def __init__(self):
        self._products: List[Product] = []

    def add_product(self, product: Product) -> None:
        self._products.append(product)

    def print_items(self) -> None:
        for product in self._products:
            print(f"{product.get_name():<15} : ${product.get_price():.2f}")

    def get_total(self) -> float:
        return sum(product.get_price() for product in self._products)


# ===== Use Case =====
def process_product(
    storage: Storage,
    product: Product,
    notifier: Notifier,
) -> None:
    storage.save(product)
    notifier.send(f"Product '{product.get_name()}' was saved successfully")


# ===== Main =====
if __name__ == "__main__":
    db_storage = DatabaseStorage()
    csv_storage = CsvStorage()

    email_notifier = EmailNotifier()
    sms_notifier = SmsNotifier()

    bread = SimpleProduct("Bread", 200.00)
    chicken = SimpleProduct("Chicken", 400.00)
    rice = SimpleProduct("Rice", 3030.00)
    peanuts = DiscountedProduct("Peanuts", 20.00, 25)

    process_product(db_storage, bread, email_notifier)
    process_product(db_storage, chicken, email_notifier)
    process_product(db_storage, rice, email_notifier)
    process_product(csv_storage, peanuts, sms_notifier)

    order = Order()
    order.add_product(bread)
    order.add_product(chicken)
    order.add_product(rice)
    order.add_product(peanuts)

    print("\nOrder items:")
    order.print_items()

    print(f"\nTotal: ${order.get_total():.2f}")
