
# T01-P03: Normalizing Vendor Price Feeds

## Problem

Normalize prices received from multiple vendors into
a consistent Decimal representation.

The input may be an integer, float, string, or None.

## Requirements

- Remove spaces and commas from strings.
- Return Decimal values with two decimal places.
- Return None for missing values.
- Raise TypeError for unsupported types.

## Concepts Covered

- Dynamic typing
- Type hints
- isinstance()
- Decimal
- String strip()
- String replace()
- quantize()
- None handling
- Exception handling
- Defensive programming

## Sample Input

```python
[499, 499.5, '1,299.00', ' 79 ', None]
```

## Expected Output

```python
[
    Decimal('499.00'),
    Decimal('499.50'),
    Decimal('1299.00'),
    Decimal('79.00'),
    None
]
```

## Program Logic

1. Check whether the input is None.
2. Check whether the input is an accepted numeric type.
3. Convert integers and floats to strings.
4. Strip whitespace and commas from strings.
5. Convert the cleaned value to Decimal.
6. Quantize the result to two decimal places.
7. Return the normalized price.

Unsupported types raise TypeError.

## Outcome

Implemented a defensive price normalization function
that handles inconsistent vendor data and uses Decimal
for financial values.
