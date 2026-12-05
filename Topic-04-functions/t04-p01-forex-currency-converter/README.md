# T04-P01: Forex Currency Converter

## Problem Description

A travel-booking website converts prices into the traveller's
preferred currency and applies an optional percentage deduction.

The program uses exchange rates to convert currencies.

## Sample Input

```python
convert(100)
convert(100, fee_pct=1.5)
```

## Sample Output

```text
8300.00
8175.50
```

## Logic

1. Define the convert() function.
2. Accept amount, source currency and target currency.
3. Create a default exchange rate dictionary if rates is None.
4. Retrieve the required exchange rate.
5. Multiply the amount by the exchange rate.
6. Calculate the optional percentage deduction.
7. Deduct the fee from the converted amount.
8. Return the amount rounded to two decimal places.

## Concepts Practiced

- Functions
- Default parameters
- Keyword-only parameters
- Dictionaries
- Return values
- Percentage calculation
- round()
- Formatted output

## Learning Outcome

Learned how to create reusable functions with default
and keyword-only parameters, use dictionaries for
exchange rates, and return formatted currency values.
