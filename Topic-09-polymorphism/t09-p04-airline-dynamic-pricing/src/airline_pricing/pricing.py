"""Airline dynamic fare pricing engine using the Strategy pattern."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable, Mapping


class PricingStrategy(ABC):
    """Interface for composable airline fare pricing rules."""

    @abstractmethod
    def apply(self, current_price: float, context: Mapping[str, object]) -> float:
        """Return adjusted fare given current price and booking context."""


class LastMinute(PricingStrategy):
    """Apply a 40% surcharge when departure is within 7 days."""

    SURCHARGE_MULTIPLIER = 1.40
    MAX_DAYS = 7

    def apply(self, current_price: float, context: Mapping[str, object]) -> float:
        """Apply last-minute surcharge if days_to_departure <= 7."""
        days = context.get("days_to_departure")
        if (
            isinstance(days, int)
            and not isinstance(days, bool)
            and 0 <= days <= self.MAX_DAYS
        ):
            return current_price * self.SURCHARGE_MULTIPLIER
        return current_price


class EarlyBird(PricingStrategy):
    """Apply a 15% discount when departure is more than 60 days away."""

    DISCOUNT_MULTIPLIER = 0.85
    MIN_DAYS_EXCLUSIVE = 60

    def apply(self, current_price: float, context: Mapping[str, object]) -> float:
        """Apply early-bird discount if days_to_departure > 60."""
        days = context.get("days_to_departure")
        if (
            isinstance(days, int)
            and not isinstance(days, bool)
            and days > self.MIN_DAYS_EXCLUSIVE
        ):
            return current_price * self.DISCOUNT_MULTIPLIER
        return current_price


class Loyalty(PricingStrategy):
    """Apply a 5% discount for Gold loyalty tier passengers."""

    GOLD_MULTIPLIER = 0.95

    def apply(self, current_price: float, context: Mapping[str, object]) -> float:
        """Apply Gold tier discount if tier matches Gold."""
        tier = context.get("tier")
        if isinstance(tier, str) and tier.strip().lower() == "gold":
            return current_price * self.GOLD_MULTIPLIER
        return current_price


def price(
    base: float,
    context: Mapping[str, object],
    strategies: Iterable[PricingStrategy],
) -> float:
    """Compute final fare by applying applicable pricing strategies in order."""
    if isinstance(base, bool) or base <= 0:
        raise ValueError("Base fare must be positive")
    current = float(base)
    for strategy in strategies:
        current = strategy.apply(current, context)
    return round(current, 2)


def main() -> None:
    """Run the sample airline dynamic pricing scenario."""
    result = price(
        5000,
        context={"days_to_departure": 3, "tier": "Gold"},
        strategies=[EarlyBird(), LastMinute(), Loyalty()],
    )
    print(result)


if __name__ == "__main__":
    main()
