"""Duck-typed payment methods and checkout processor."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol


def _validate_positive_amount(amount: float) -> float:
    """Validate that a payment amount is strictly positive."""
    if isinstance(amount, bool) or amount <= 0:
        raise ValueError("Payment amount must be positive")
    return float(amount)


class PaymentMethod(Protocol):
    """Structural duck-typing protocol for any payment method."""

    def pay(self, amount: float) -> str:
        """Process a payment and return a receipt message."""


class CardPayment:
    """Card payment charging a 2% processing fee."""

    FEE_RATE = 0.02

    def __init__(self, last4: str) -> None:
        """Initialize card payment with card digits."""
        cleaned = last4.strip()
        if not cleaned or len(cleaned) < 4:
            raise ValueError("Card last4 must contain at least 4 characters")
        self.last4 = cleaned[-4:]

    def pay(self, amount: float) -> str:
        """Charge the card with a 2% fee."""
        amt = _validate_positive_amount(amount)
        fee = amt * self.FEE_RATE
        return f"Card ****{self.last4} charged {amt:.2f} (fee {fee:.2f})"


class UpiPayment:
    """UPI payment with zero fee."""

    def __init__(self, upi_id: str) -> None:
        """Initialize UPI payment with a valid UPI handle."""
        cleaned = upi_id.strip()
        if not cleaned or "@" not in cleaned:
            raise ValueError("UPI ID must contain '@'")
        self.upi_id = cleaned

    def pay(self, amount: float) -> str:
        """Process a zero-fee UPI payment."""
        amt = _validate_positive_amount(amount)
        return f"UPI {self.upi_id} paid {amt:.2f} (fee 0.00)"


class WalletPayment:
    """Digital wallet payment deducting from a stored balance."""

    def __init__(self, balance: float) -> None:
        """Initialize a wallet with a non-negative balance."""
        if isinstance(balance, bool) or balance < 0:
            raise ValueError("Wallet balance must be non-negative")
        self.balance = float(balance)

    def pay(self, amount: float) -> str:
        """Deduct amount from wallet balance if sufficient funds exist."""
        amt = _validate_positive_amount(amount)
        if amt > self.balance:
            raise ValueError("Insufficient wallet balance")
        self.balance -= amt
        return f"Wallet debited {amt:.2f} (balance left {self.balance:.2f})"


def checkout(methods: Iterable[PaymentMethod], amount: float) -> list[str]:
    """Process an amount across duck-typed payment methods."""
    amt = _validate_positive_amount(amount)
    return [method.pay(amt) for method in methods]


def main() -> None:
    """Run the sample checkout scenario."""
    methods: list[PaymentMethod] = [
        CardPayment("1234"),
        UpiPayment("asha@upi"),
        WalletPayment(balance=700),
    ]
    print(checkout(methods, 500))


if __name__ == "__main__":
    main()
