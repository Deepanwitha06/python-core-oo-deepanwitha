"""
Module: tax
Purpose: Provides GST calculation functionality.
"""

def gst(amount: float, gst_rate: float = 0.18) -> float:
    """Calculate GST for the given amount."""
    return amount * gst_rate