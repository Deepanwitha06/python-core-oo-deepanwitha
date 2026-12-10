"""Tests for shopping cart with shared tax configuration."""

import pytest

from shopping_cart.cart import Cart


def test_sample_from_items_totals() -> None:
    cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
    assert cart.subtotal == 150
    assert cart.tax == 27.0
    assert cart.total == 177.0


def test_empty_cart_totals() -> None:
    cart = Cart()
    assert cart.items == []
    assert cart.subtotal == 0
    assert cart.tax == 0.0
    assert cart.total == 0.0


def test_instances_do_not_share_items_list() -> None:
    cart_a = Cart()
    cart_b = Cart()
    cart_a.add_item("Pen", 10, 2)
    assert len(cart_a.items) == 1
    assert cart_b.items == []


def test_shared_tax_rate_change_updates_all_carts() -> None:
    original_rate = Cart.TAX_RATE
    try:
        cart_a = Cart.from_items([("Book", 100, 1)])
        cart_b = Cart.from_items([("Bag", 200, 1)])
        Cart.TAX_RATE = 0.12
        assert cart_a.tax == 12.0
        assert cart_a.total == 112.0
        assert cart_b.tax == 24.0
        assert cart_b.total == 224.0
    finally:
        Cart.TAX_RATE = original_rate


def test_format_money_staticmethod() -> None:
    assert Cart.format_money(177) == "177.00"
    assert Cart.format_money(27.5) == "27.50"
    cart = Cart()
    assert cart.format_money(150.125) == "150.12"


def test_add_item_validation() -> None:
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add_item("", 10, 1)
    with pytest.raises(ValueError):
        cart.add_item("Pen", -5, 1)
    with pytest.raises(ValueError):
        cart.add_item("Pen", 10, 0)
    with pytest.raises(ValueError):
        cart.add_item("Pen", 10, -2)
