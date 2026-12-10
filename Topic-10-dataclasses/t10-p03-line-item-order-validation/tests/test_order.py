"""Tests for LineItem and Order validation dataclasses."""

import pytest

from order_validation.order import LineItem, Order


def test_sample_order_total_and_zero_qty_rejection() -> None:
    order = Order("O1", [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)])
    assert order.total == 1148.0

    with pytest.raises(ValueError, match="^qty must be positive for sku P2$"):
        Order("O2", [LineItem("P2", 0, 150.0)])


def test_rejects_negative_qty_and_negative_price() -> None:
    with pytest.raises(ValueError, match="qty must be positive for sku P1"):
        LineItem("P1", -3, 100.0)
    with pytest.raises(ValueError, match="unit_price must be non-negative for sku P1"):
        LineItem("P1", 2, -10.0)


def test_allows_zero_unit_price_for_promotional_items() -> None:
    order = Order("O3", [LineItem("FREE1", 1, 0.0), LineItem("P1", 2, 250.0)])
    assert order.total == 500.0


def test_empty_order_defaults_and_isolated_items() -> None:
    o1 = Order("O1")
    o2 = Order("O2")
    o1.items.append(LineItem("P1", 1, 99.0))
    assert o1.total == 99.0
    assert o2.items == []
    assert o2.total == 0.0


def test_rejects_empty_sku_and_empty_order_id() -> None:
    with pytest.raises(ValueError):
        LineItem("   ", 1, 10.0)
    with pytest.raises(ValueError):
        Order("")


def test_rejects_boolean_numeric_fields() -> None:
    with pytest.raises(ValueError):
        LineItem("P1", True, 10.0)
    with pytest.raises(ValueError):
        LineItem("P1", 1, False)
