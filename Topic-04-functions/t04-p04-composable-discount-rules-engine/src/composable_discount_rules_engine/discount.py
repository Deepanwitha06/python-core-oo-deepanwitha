"""
Project: Composable Discount Rules Engine

Problem:
Create reusable discount rules using closures
and apply them in sequence using a function pipeline.

Concepts:
- First-class functions
- Closures
- Nested functions
- Higher-order functions
- Function pipelines
"""


def percent_off(pct):
    """
    Create a percentage discount rule.

    The returned function remembers the percentage.
    """

    def apply_percentage(price):
        discount = price * pct / 100
        return price - discount

    return apply_percentage


def flat_off(amount):
    """
    Create a fixed amount discount rule.

    The returned function remembers the discount amount.
    """

    def apply_flat_discount(price):
        return price - amount

    return apply_flat_discount


def min_price(floor):
    """
    Create a minimum price rule.

    The returned function remembers the minimum price.
    """

    def enforce_minimum(price):
        return max(price, floor)

    return enforce_minimum


def apply_discounts(price, rules):
    """
    Apply discount rules sequentially.

    Each rule receives the updated price
    returned by the previous rule.
    """

    for rule in rules:
        price = rule(price)

    return round(price, 2)


if __name__ == "__main__":

    result1 = apply_discounts(
        2000.0,
        [
            percent_off(10),
            flat_off(100),
            min_price(500)
        ]
    )

    result2 = apply_discounts(
        550.0,
        [
            percent_off(10),
            flat_off(100),
            min_price(500)
        ]
    )

    print("Final price 1:", result1)
    print("Final price 2:", result2)
