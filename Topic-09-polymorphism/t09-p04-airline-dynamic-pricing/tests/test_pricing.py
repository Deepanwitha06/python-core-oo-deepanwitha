"""Tests for airline dynamic pricing strategies."""

from collections.abc import Mapping

import pytest

from airline_pricing.pricing import (
    EarlyBird,
    LastMinute,
    Loyalty,
    PricingStrategy,
    price,
)


def test_sample_last_minute_and_gold_loyalty() -> None:
    result = price(
        5000,
        context={"days_to_departure": 3, "tier": "Gold"},
        strategies=[EarlyBird(), LastMinute(), Loyalty()],
    )
    assert result == 6650.0


def test_early_bird_boundary_conditions() -> None:
    strategies = [EarlyBird()]
    assert price(1000, {"days_to_departure": 60}, strategies) == 1000.0
    assert price(1000, {"days_to_departure": 61}, strategies) == 850.0


def test_last_minute_boundary_conditions() -> None:
    strategies = [LastMinute()]
    assert price(1000, {"days_to_departure": 7}, strategies) == 1400.0
    assert price(1000, {"days_to_departure": 8}, strategies) == 1000.0


def test_loyalty_applies_only_to_gold_tier() -> None:
    strategies = [Loyalty()]
    assert price(2000, {"tier": "Silver"}, strategies) == 2000.0
    assert price(2000, {"tier": "Gold"}, strategies) == 1900.0


def test_custom_strategy_composes_in_order() -> None:
    class FestivalFee(PricingStrategy):
        def apply(self, current_price: float, context: Mapping[str, object]) -> float:
            if context.get("festival"):
                return current_price + 500
            return current_price

    # (5000 + 500) * 0.95 = 5225.0 vs (5000 * 0.95) + 500 = 5250.0
    ctx = {"tier": "Gold", "festival": True}
    assert price(5000, ctx, [FestivalFee(), Loyalty()]) == 5225.0
    assert price(5000, ctx, [Loyalty(), FestivalFee()]) == 5250.0


def test_abstract_pricing_strategy_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        PricingStrategy()  # type: ignore[abstract]


def test_rejects_non_positive_base_fare() -> None:
    with pytest.raises(ValueError):
        price(0, {}, [])
    with pytest.raises(ValueError):
        price(-500, {}, [])
