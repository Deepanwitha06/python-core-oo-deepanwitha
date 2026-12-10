# T09-P05: Multi-Country Tax Calculators

## Problem

Implement `TaxPolicy` implementations registered via `@register(region)` and
`tax_for(region, amount: Money) -> Money` reusing the immutable `Money` value
object from Topic 7.5. Unknown regions raise `UnknownRegionError`.

## Concepts Covered

- Polymorphism with a decorator-populated registry
- Open-Closed Principle for onboarding new tax regions
- Reusing an immutable `Money` value object with `Decimal` arithmetic

## Sample Input

```python
tax_for('IN', Money(Decimal('1000'), 'INR'))
tax_for('AE', Money(Decimal('1000'), 'AED'))
tax_for('US-CA', Money(Decimal('1000'), 'USD'))
```

## Expected Output

```text
Money(180.00, 'INR')
Money(50.00, 'AED')
Money(72.50, 'USD')
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m tax_calculators.taxes
ruff check .
black --check .
mypy src
pytest -q
```
