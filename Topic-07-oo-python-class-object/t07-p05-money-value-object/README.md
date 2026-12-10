# T07-P05: Money Value Object for a Billing System

## Problem

Build an immutable, hashable `Money(amount: Decimal, currency: str)` value object
that implements `__add__`, `__sub__`, `__mul__` (by `int`), `__eq__`, `__lt__`,
`__hash__`, and `__repr__`, and raises `CurrencyMismatchError` when mixing
different currencies.

## Concepts Covered

- Immutable value objects (`__slots__`, read-only properties, `__setattr__`)
- `Decimal` precision for financial calculations
- Operator overloading (`__add__`, `__sub__`, `__mul__`, `__rmul__`)
- Rich comparisons and hashing (`__eq__`, `__lt__`, `__hash__`)
- Custom domain exceptions (`CurrencyMismatchError`)

## Sample Input

```python
a = Money(Decimal('100.00'), 'INR')
b = Money(Decimal('50.50'), 'INR')
print(a + b)
print(a * 3)
print(sorted([a, b]))
Money(Decimal('1'), 'USD') + a
```

## Expected Output

```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
CurrencyMismatchError: cannot add USD to INR
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m money_value.money
ruff check .
black --check .
mypy src
pytest -q
```
