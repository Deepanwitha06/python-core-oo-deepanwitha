# T01-P04: Type-Safe Courier Rate Calculator

## Problem Statement

Implement a courier shipping calculator using Python Literal
types, type hints, and Decimal for accurate monetary calculations.

## Concepts Used

- Literal types
- Type annotations
- Decimal arithmetic
- Default arguments
- Static type checking with mypy

## Shipping Rates

| Service | Base Charge | Per KG |
| --- | --- | --- |
| Standard | 40 | 12 |
| Express | 90 | 20 |

- National delivery multiplier: 1.5
- Insurance charge: 2%

## Sample Input

```python
ship_cost("express", 2.5, "national", insured=True)
```

## Expected Output

```text
214.20
```

## Run the Program

```powershell
python src/courier_rate_calculator/calculator.py
```

## Run Static Type Checking

```powershell
python -m mypy src/courier_rate_calculator/calculator.py
```

## Learning Outcome

Learn how Literal types and mypy identify invalid values
before runtime, improving reliability in Python applications.
