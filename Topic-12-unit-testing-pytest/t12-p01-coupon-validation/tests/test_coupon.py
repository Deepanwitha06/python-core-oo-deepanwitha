"""Parametrized pytest suite for coupon validation."""

import pytest

from coupon_engine.coupon import InvalidCouponError, apply_coupon


@pytest.mark.parametrize(
    ("total", "code", "expected"),
    [
        (1000, "SAVE10", 900.0),
        (1000, "FLAT200", 800.0),
        (150, "FLAT200", 0.0),
        (200, "FLAT200", 0.0),
        (0, "SAVE10", 0.0),
    ],
)
def test_apply_coupon_valid_codes(total: float, code: str, expected: float) -> None:
    assert apply_coupon(total, code) == expected


@pytest.mark.parametrize("code", ["BAD", "", "   ", "SAVE50"])
def test_apply_coupon_invalid_code_raises(code: str) -> None:
    with pytest.raises(InvalidCouponError):
        apply_coupon(1000, code)


def test_apply_coupon_rejects_negative_total() -> None:
    with pytest.raises(ValueError):
        apply_coupon(-10, "SAVE10")
