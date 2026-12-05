"""
Project: Normalizing Vendor Price Feeds

Problem:
Normalize prices received from multiple vendors
into a consistent Decimal representation.

Concepts:
- Dynamic typing
- Type hints
- Decimal
- String manipulation
- Type checking
- None handling
- Exception handling
"""

from decimal import Decimal


def normalize_price(value: int | float | str | None) -> Decimal | None:
    """
    Normalize vendor price values into Decimal
    with exactly two decimal places.
    """

    if value is None:
        return None

    if isinstance(value, bool):
        raise TypeError("Boolean values are not valid prices")

    if isinstance(value, (int, float)):
        value = str(value)

    elif isinstance(value, str):
        value = value.strip().replace(",", "")

    else:
        raise TypeError("Price must be int, float, str, or None")

    price = Decimal(value)

    return price.quantize(Decimal("0.01"))


if __name__ == "__main__":

    vendor_prices = [
        499,
        499.5,
        "1,299.00",
        " 79 ",
        None
    ]

    normalized_prices = [
        normalize_price(price)
        for price in vendor_prices
    ]

    print(normalized_prices)
