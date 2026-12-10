"""Order and LineItem dataclasses with __post_init__ invariant validation."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class LineItem:
    """Validated order line item."""

    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        """Validate SKU, positive quantity, and non-negative unit price."""
        if not self.sku or not self.sku.strip():
            raise ValueError("sku must not be empty")
        if isinstance(self.qty, bool) or self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if isinstance(self.unit_price, bool) or self.unit_price < 0:
            raise ValueError(f"unit_price must be non-negative for sku {self.sku}")

    @property
    def subtotal(self) -> float:
        """Return line item subtotal."""
        return self.qty * self.unit_price


@dataclass
class Order:
    """Customer order aggregating validated line items."""

    order_id: str
    items: list[LineItem] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate order identifier."""
        if not self.order_id or not self.order_id.strip():
            raise ValueError("order_id must not be empty")

    @property
    def total(self) -> float:
        """Return total payable order amount."""
        return round(sum(item.subtotal for item in self.items), 2)


def main() -> None:
    """Run the sample order and line item validation scenario."""
    order = Order("O1", [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)])
    print(order.total)
    try:
        Order("O2", [LineItem("P2", 0, 150.0)])
    except ValueError as exc:
        print(f"ValueError: {exc}")


if __name__ == "__main__":
    main()
