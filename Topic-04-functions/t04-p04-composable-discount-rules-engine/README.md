# T04-P04: Composable Discount Rules Engine

## Problem

Create a composable discount engine using first-class functions
and closures.

The engine supports three reusable discount rules:

- `percent_off(pct)` - Applies a percentage discount.
- `flat_off(amount)` - Applies a fixed amount discount.
- `min_price(floor)` - Ensures the final price does not fall below a minimum.

The `apply_discounts(price, rules)` function applies the supplied
rules in their given order.

## Concepts Covered

- First-class functions
- Closures
- Nested functions
- Higher-order functions
- Function pipelines
- List of functions

## Sample Input

```python
apply_discounts(
    2000.0,
    [percent_off(10), flat_off(100), min_price(500)]
)

apply_discounts(
    550.0,
    [percent_off(10), flat_off(100), min_price(500)]
)
```

## Expected Output

```text
1700.0
500.0
```

## Program Logic

1. Each rule factory accepts a configuration value.
2. Each factory returns an inner function.
3. The inner function remembers the configuration value through a closure.
4. All returned functions are stored in a list.
5. `apply_discounts()` executes the rules sequentially.
6. The updated price is passed to the next rule.
7. The final price is returned.

## Outcome

Implemented a reusable discount rules engine without
adding separate conditional branches for every campaign.
New discount rules can be added independently.
