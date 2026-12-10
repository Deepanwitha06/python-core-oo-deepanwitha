"""Savings account implementation with encapsulation and input validation."""

from __future__ import annotations


class Account:
    """Represent a bank savings account with safe deposit and withdrawal rules."""

    def __init__(self, owner: str, balance: float = 0) -> None:
        """Initialize an account with an owner name and non-negative balance."""
        if not owner or not owner.strip():
            raise ValueError("Owner name must not be empty")
        if isinstance(balance, bool) or balance < 0:
            raise ValueError("Initial balance must be non-negative")
        self._owner = owner.strip()
        self._balance: float = balance

    @property
    def owner(self) -> str:
        """Return the account owner's name."""
        return self._owner

    @property
    def balance(self) -> float:
        """Return the current account balance."""
        return self._balance

    def deposit(self, amount: float) -> None:
        """Deposit a positive amount into the account."""
        if isinstance(amount, bool) or amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        """Withdraw a positive amount if sufficient balance is available."""
        if isinstance(amount, bool) or amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= amount


def main() -> None:
    """Run the sample savings account scenario."""
    acc = Account("Asha", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.balance)
    try:
        acc.withdraw(5000)
    except ValueError as exc:
        print(f"ValueError: {exc}")


if __name__ == "__main__":
    main()
