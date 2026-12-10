"""Shopping cart with class-level tax configuration and computed properties."""

from __future__ import annotations

from collections.abc import Iterable
from typing import ClassVar


class Cart:
    """Represent a shopping cart sharing a single class-level GST tax rate."""

    TAX_RATE: ClassVar[float] = 0.18

    def __init__(self) -> None:
        """Initialize an empty shopping cart."""
        self.items: list[tuple[str, float, int]] = []

    def add_item(self, name: str, price: float, qty: int) -> None:
        """Add an item with validated name, unit price, and quantity."""
        if not name or not name.strip():
            raise ValueError("Item name must not be empty")
        if isinstance(price, bool) or price < 0:
            raise ValueError("Item price must be non-negative")
        if isinstance(qty, bool) or qty <= 0:
            raise ValueError("Item quantity must be positive")
        self.items.append((name.strip(), price, qty))

    @classmethod
    def from_items(cls, items: Iterable[tuple[str, float, int]]) -> Cart:
        """Construct a Cart populated from an iterable of (name, price, qty)."""
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value: float) -> str:
        """Format a monetary amount to two decimal places."""
        return f"{value:.2f}"

    @property
    def subtotal(self) -> float:
        """Return the pre-tax subtotal across all cart items."""
        return sum(price * qty for _, price, qty in self.items)

    @property
    def tax(self) -> float:
        """Return the GST tax amount computed from the shared TAX_RATE."""
        return round(self.subtotal * self.TAX_RATE, 2)

    @property
    def total(self) -> float:
        """Return the final payable total including tax."""
        return round(self.subtotal + self.tax, 2)


def main() -> None:
    """Run the sample shopping cart scenario."""
    cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
    print(cart.subtotal, cart.tax, cart.total)


if __name__ == "__main__":
    main()
