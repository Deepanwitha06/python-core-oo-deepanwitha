"""
Razorpay Payment Provider
"""


def charge(amount: float) -> None:
    print(f"Charged {amount:g} via razorpay")