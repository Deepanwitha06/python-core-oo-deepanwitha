"""Coupon discount calculation with boundary clamping and custom error."""

from __future__ import annotations


class InvalidCouponError(Exception):
    """Raised when an unrecognized coupon code is applied."""


def apply_coupon(total: float, code: str) -> float:
    """Apply a coupon code to a non-negative cart total."""
    if isinstance(total, bool) or total < 0:
        raise ValueError("Cart total must be non-negative")

    normalized = code.strip().upper()
    if normalized == "SAVE10":
        return round(float(total) * 0.90, 2)
    if normalized == "FLAT200":
        return round(max(0.0, float(total) - 200.0), 2)

    raise InvalidCouponError(f"Unknown coupon code: {code!r}")


def main() -> None:
    """Run the sample coupon validation scenarios."""
    print(apply_coupon(1000, "SAVE10"))
    print(apply_coupon(1000, "FLAT200"))
    print(apply_coupon(150, "FLAT200"))
    try:
        apply_coupon(1000, "BAD")
    except InvalidCouponError:
        print("InvalidCouponError")


if __name__ == "__main__":
    main()
