"""Immutable retail product catalog record using frozen dataclasses."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Product:
    """Immutable product catalog entry."""

    sku: str
    name: str
    price: float

    def __post_init__(self) -> None:
        """Validate SKU, name, and price after initialization."""
        if not self.sku or not self.sku.strip():
            raise ValueError("SKU must not be empty")
        if not self.name or not self.name.strip():
            raise ValueError("Product name must not be empty")
        if isinstance(self.price, bool) or self.price < 0:
            raise ValueError("Price must be non-negative")


def sort_by_price(products: Iterable[Product]) -> list[Product]:
    """Return products sorted in ascending order of price."""
    return sorted(products, key=lambda product: product.price)


def main() -> None:
    """Run the sample frozen product catalog scenario."""
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99),
    ]
    print([p.name for p in sort_by_price(items)])
    try:
        items[0].price = 1  # type: ignore[misc]
    except FrozenInstanceError as exc:
        print(f"FrozenInstanceError: {exc}")


if __name__ == "__main__":
    main()
