"""Tests for frozen Product dataclass."""

from dataclasses import FrozenInstanceError

import pytest

from product_catalog.product import Product, sort_by_price


def test_sample_sorting_and_frozen_error() -> None:
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99),
    ]
    assert [p.name for p in sort_by_price(items)] == ["Cable", "Mouse", "Keyboard"]

    with pytest.raises(FrozenInstanceError, match="cannot assign to field 'price'"):
        items[0].price = 1  # type: ignore[misc]


def test_frozen_product_is_hashable_and_supports_equality() -> None:
    p1 = Product("P1", "Keyboard", 1299)
    p2 = Product("P1", "Keyboard", 1299)
    assert p1 == p2
    assert hash(p1) == hash(p2)
    assert len({p1, p2}) == 1


def test_cannot_modify_any_field_or_delete_field() -> None:
    p = Product("P1", "Keyboard", 1299)
    with pytest.raises(FrozenInstanceError):
        p.name = "Monitor"  # type: ignore[misc]
    with pytest.raises(FrozenInstanceError):
        del p.sku  # type: ignore[misc]


def test_sort_by_price_handles_empty_input() -> None:
    assert sort_by_price([]) == []


def test_rejects_invalid_product_fields() -> None:
    with pytest.raises(ValueError):
        Product("", "Mouse", 499)
    with pytest.raises(ValueError):
        Product("P3", "   ", 499)
    with pytest.raises(ValueError):
        Product("P3", "Mouse", -1)
