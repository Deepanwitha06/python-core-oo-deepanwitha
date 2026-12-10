"""Immutable Money value object for currency-safe billing arithmetic."""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal


class CurrencyMismatchError(Exception):
    """Raised when arithmetic or ordering mixes different currencies."""


class Money:
    """Immutable monetary value object bound to a specific currency."""

    __slots__ = ("_amount", "_currency")
    _amount: Decimal
    _currency: str
    _QUANTUM = Decimal("0.01")

    def __init__(self, amount: Decimal, currency: str) -> None:
        """Initialize an immutable Money instance quantized to two decimal places."""
        if not isinstance(amount, Decimal):
            raise TypeError("amount must be a Decimal")
        if not amount.is_finite():
            raise ValueError("amount must be finite")
        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("currency must be a non-empty string")

        quantized = amount.quantize(self._QUANTUM, rounding=ROUND_HALF_UP)
        object.__setattr__(self, "_amount", quantized)
        object.__setattr__(self, "_currency", currency.strip().upper())

    @property
    def amount(self) -> Decimal:
        """Return the monetary amount."""
        return self._amount

    @property
    def currency(self) -> str:
        """Return the ISO-style currency code."""
        return self._currency

    def __setattr__(self, name: str, value: object) -> None:
        """Prevent mutation after initialization."""
        raise AttributeError("Money instances are immutable")

    def __delattr__(self, name: str) -> None:
        """Prevent attribute deletion."""
        raise AttributeError("Money instances are immutable")

    def __add__(self, other: object) -> Money:
        """Add two Money values of the same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot add {self._currency} to {other._currency}"
            )
        return Money(self._amount + other._amount, self._currency)

    def __sub__(self, other: object) -> Money:
        """Subtract two Money values of the same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot subtract {other._currency} from {self._currency}"
            )
        return Money(self._amount - other._amount, self._currency)

    def __mul__(self, factor: object) -> Money:
        """Multiply a Money value by an integer factor."""
        if isinstance(factor, bool) or not isinstance(factor, int):
            return NotImplemented
        return Money(self._amount * factor, self._currency)

    def __rmul__(self, factor: object) -> Money:
        """Support integer * Money multiplication."""
        return self.__mul__(factor)

    def __eq__(self, other: object) -> bool:
        """Check equality by both amount and currency."""
        if not isinstance(other, Money):
            return NotImplemented
        return self._amount == other._amount and self._currency == other._currency

    def __lt__(self, other: object) -> bool:
        """Compare two Money values of the same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot compare {self._currency} with {other._currency}"
            )
        return self._amount < other._amount

    def __hash__(self) -> int:
        """Return hash consistent with equality for set and dict usage."""
        return hash((self._amount, self._currency))

    def __repr__(self) -> str:
        """Return unambiguous developer representation."""
        return f"Money({self._amount}, {self._currency!r})"


def main() -> None:
    """Run the sample billing money scenario."""
    a = Money(Decimal("100.00"), "INR")
    b = Money(Decimal("50.50"), "INR")
    print(a + b)
    print(a * 3)
    print(sorted([a, b]))
    try:
        _ = Money(Decimal(1), "USD") + a
    except CurrencyMismatchError as exc:
        print(f"CurrencyMismatchError: {exc}")


if __name__ == "__main__":
    main()
