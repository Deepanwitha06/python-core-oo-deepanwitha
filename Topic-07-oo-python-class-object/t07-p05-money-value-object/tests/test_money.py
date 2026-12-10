"""Tests for the Money value object."""

from decimal import Decimal

import pytest

from money_value.money import CurrencyMismatchError, Money


def test_sample_arithmetic_sorting_and_mismatch() -> None:
    a = Money(Decimal("100.00"), "INR")
    b = Money(Decimal("50.50"), "INR")

    assert repr(a + b) == "Money(150.50, 'INR')"
    assert repr(a * 3) == "Money(300.00, 'INR')"
    assert repr(sorted([a, b])) == "[Money(50.50, 'INR'), Money(100.00, 'INR')]"

    with pytest.raises(CurrencyMismatchError, match="^cannot add USD to INR$"):
        _ = Money(Decimal(1), "USD") + a


def test_subtraction_same_and_mismatched_currency() -> None:
    a = Money(Decimal("100.00"), "INR")
    b = Money(Decimal("50.50"), "INR")
    assert a - b == Money(Decimal("49.50"), "INR")

    with pytest.raises(CurrencyMismatchError):
        _ = a - Money(Decimal("10.00"), "USD")


def test_multiplication_rules() -> None:
    a = Money(Decimal("25.50"), "INR")
    assert 2 * a == Money(Decimal("51.00"), "INR")
    assert a * 0 == Money(Decimal("0.00"), "INR")

    with pytest.raises(TypeError):
        _ = a * 1.5  # type: ignore[operator]
    with pytest.raises(TypeError):
        _ = a * True


def test_equality_hashing_sets_and_dict_keys() -> None:
    m1 = Money(Decimal(10), "inr")
    m2 = Money(Decimal("10.00"), "INR")
    usd = Money(Decimal("10.00"), "USD")

    assert m1 == m2
    assert hash(m1) == hash(m2)
    assert m1 != usd
    assert (m1 == "10.00 INR") is False

    unique = {m1, m2, usd}
    assert len(unique) == 2
    ledger = {m1: "India", usd: "US"}
    assert ledger[m2] == "India"
    assert ledger[usd] == "US"


def test_ordering_rejects_mismatched_currency() -> None:
    inr = Money(Decimal("100.00"), "INR")
    usd = Money(Decimal("1.00"), "USD")

    with pytest.raises(CurrencyMismatchError):
        _ = usd < inr


def test_immutability_prevents_attribute_modification() -> None:
    m = Money(Decimal("100.00"), "INR")

    with pytest.raises(AttributeError):
        m.amount = Decimal("200.00")  # type: ignore[misc]
    with pytest.raises(AttributeError):
        m.currency = "USD"  # type: ignore[misc]
    with pytest.raises(AttributeError):
        m._amount = Decimal("200.00")  # type: ignore[misc]
    with pytest.raises(AttributeError):
        del m.amount  # type: ignore[misc]


def test_constructor_validation() -> None:
    with pytest.raises(TypeError):
        Money(100, "INR")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        Money(Decimal("NaN"), "INR")
    with pytest.raises(ValueError):
        Money(Decimal("Infinity"), "INR")
    with pytest.raises(ValueError):
        Money(Decimal("10.00"), "   ")
