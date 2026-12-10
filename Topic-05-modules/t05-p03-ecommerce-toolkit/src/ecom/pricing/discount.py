"""
Module: discount
Purpose: Provides discount calculation functionality.
"""

def apply_discount(amount: float, discount_rate: float) -> float:
    """Return the amount after applying a discount."""
    if not 0 <= discount_rate <= 1:
        raise ValueError("Discount rate must be between 0 and 1.")

    return amount * (1 - discount_rate)