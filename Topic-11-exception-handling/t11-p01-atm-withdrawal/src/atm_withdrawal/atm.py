"""ATM withdrawal handler using try/except/else and specific exceptions."""

from __future__ import annotations


class InsufficientFundsError(ValueError):
    """Raised when the requested withdrawal exceeds the available balance."""


def atm_withdraw(balance: int, user_input: str) -> int:
    """Process an ATM withdrawal request and return the resulting balance."""
    if isinstance(balance, bool) or balance < 0:
        raise ValueError("Balance must be a non-negative integer")

    try:
        amount = int(user_input.strip())
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > balance:
            raise InsufficientFundsError("Insufficient funds")
    except InsufficientFundsError:
        print(f"Insufficient funds. Balance: {balance}")
        return balance
    except (ValueError, AttributeError):
        print("Please enter a valid number")
        return balance
    else:
        new_balance = balance - amount
        print(f"Dispensed {amount}. Balance: {new_balance}")
        return new_balance


def main() -> None:
    """Run the sample ATM withdrawal scenarios."""
    atm_withdraw(2000, "500")
    atm_withdraw(2000, "abc")
    atm_withdraw(2000, "2500")


if __name__ == "__main__":
    main()
