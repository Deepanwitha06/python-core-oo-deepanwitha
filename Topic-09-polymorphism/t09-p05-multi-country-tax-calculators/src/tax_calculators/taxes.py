"""Extensible regional tax policies using a decorator-based registry."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable
from decimal import Decimal
from typing import TypeVar

from tax_calculators.money import Money

PolicyT = TypeVar("PolicyT", bound="TaxPolicy")


class UnknownRegionError(Exception):
    """Raised when calculating tax for an unregistered region."""


class TaxPolicy(ABC):
    """Abstract regional tax calculation policy."""

    @abstractmethod
    def compute(self, amount: Money) -> Money:
        """Compute tax due on the given monetary amount."""


class RateTaxPolicy(TaxPolicy):
    """Flat percentage tax policy computed with Decimal precision."""

    rate: Decimal

    def compute(self, amount: Money) -> Money:
        """Return tax amount for a flat regional percentage rate."""
        return Money(amount.amount * self.rate, amount.currency)


_REGISTRY: dict[str, TaxPolicy] = {}


def register(region: str) -> Callable[[type[PolicyT]], type[PolicyT]]:
    """Register a TaxPolicy subclass for the specified region code."""
    code = region.strip().upper()
    if not code:
        raise ValueError("Region code must not be empty")

    def decorator(policy_cls: type[PolicyT]) -> type[PolicyT]:
        _REGISTRY[code] = policy_cls()
        return policy_cls

    return decorator


@register("IN")
class IndiaGstPolicy(RateTaxPolicy):
    """India Goods and Services Tax (18%)."""

    rate = Decimal("0.18")


@register("AE")
class UaeVatPolicy(RateTaxPolicy):
    """UAE Value Added Tax (5%)."""

    rate = Decimal("0.05")


@register("US-CA")
class CaliforniaSalesTaxPolicy(RateTaxPolicy):
    """US California state sales tax (7.25%)."""

    rate = Decimal("0.0725")


def tax_for(region: str, amount: Money) -> Money:
    """Compute tax for a registered region and Money amount."""
    code = region.strip().upper()
    policy = _REGISTRY.get(code)
    if policy is None:
        raise UnknownRegionError(f"Unknown tax region: {region!r}")
    return policy.compute(amount)


def main() -> None:
    """Run the sample multi-country tax calculation scenario."""
    print(tax_for("IN", Money(Decimal(1000), "INR")))
    print(tax_for("AE", Money(Decimal(1000), "AED")))
    print(tax_for("US-CA", Money(Decimal(1000), "USD")))


if __name__ == "__main__":
    main()
