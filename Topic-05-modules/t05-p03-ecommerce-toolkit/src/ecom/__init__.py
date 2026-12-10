"""
E-Commerce Toolkit
Public API for the ecom package.
"""

from .pricing.tax import gst


def calculate_total(
    prices: list[float],
    gst_rate: float = 0.18
) -> float:
    """Calculate the total price including GST."""
    subtotal = sum(prices)
    tax_amount = gst(subtotal, gst_rate)

    return subtotal + tax_amount


__all__ = ["calculate_total"]