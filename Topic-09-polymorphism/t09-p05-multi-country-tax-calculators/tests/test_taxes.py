"""Tests for multi-country tax calculators and registry."""

from decimal import Decimal

import pytest

from tax_calculators.money import CurrencyMismatchError, Money
from tax_calculators.taxes import (
    RateTaxPolicy,
    TaxPolicy,
    UnknownRegionError,
    register,
    tax_for,
)


def test_sample_regional_taxes() -> None:
    assert repr(tax_for("IN", Money(Decimal(1000), "INR"))) == "Money(180.00, 'INR')"
    assert repr(tax_for("AE", Money(Decimal(1000), "AED"))) == "Money(50.00, 'AED')"
    assert repr(tax_for("US-CA", Money(Decimal(1000), "USD"))) == "Money(72.50, 'USD')"


def test_unknown_region_raises_error() -> None:
    with pytest.raises(UnknownRegionError):
        tax_for("UK", Money(Decimal(1000), "GBP"))
    with pytest.raises(UnknownRegionError):
        tax_for("   ", Money(Decimal(1000), "USD"))


def test_region_lookup_normalizes_whitespace_and_case() -> None:
    assert tax_for("in", Money(Decimal(500), "INR")) == Money(Decimal(90), "INR")
    assert tax_for(" us-ca ", Money(Decimal(200), "USD")) == Money(
        Decimal("14.50"), "USD"
    )


def test_register_decorator_allows_adding_new_country_dynamically() -> None:
    @register("SG")
    class SingaporeGstPolicy(RateTaxPolicy):
        rate = Decimal("0.09")

    assert tax_for("SG", Money(Decimal(1000), "SGD")) == Money(Decimal(90), "SGD")


def test_register_rejects_empty_region_code() -> None:
    with pytest.raises(ValueError):
        register("   ")


def test_abstract_tax_policy_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        TaxPolicy()  # type: ignore[abstract]


def test_money_value_object_safety_preserved() -> None:
    tax_in = tax_for("IN", Money(Decimal(1000), "INR"))
    tax_us = tax_for("US-CA", Money(Decimal(1000), "USD"))
    with pytest.raises(CurrencyMismatchError):
        _ = tax_in + tax_us
