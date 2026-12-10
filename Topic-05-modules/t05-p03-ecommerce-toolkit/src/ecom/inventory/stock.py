"""
Module: stock
Purpose: Provides basic inventory stock operations.
"""

def is_available(quantity: int, requested_quantity: int) -> bool:
    """Check whether the requested quantity is available."""
    if quantity < 0 or requested_quantity < 0:
        raise ValueError("Quantities cannot be negative.")

    return quantity >= requested_quantity