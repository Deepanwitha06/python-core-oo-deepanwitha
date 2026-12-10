# T09-P04: Airline Dynamic Pricing Strategies

## Problem

Implement a `PricingStrategy` interface and concrete rules `LastMinute` (+40%
within 7 days), `EarlyBird` (-15% more than 60 days away), and `Loyalty`
(-5% for Gold tier), plus `price(base, context, strategies)` that composes
applicable rules in order.

## Concepts Covered

- Strategy pattern
- Sequential rule composition
- Open-Closed Principle for adding/retiring pricing rules

## Sample Input

```python
price(5000, context={'days_to_departure': 3, 'tier': 'Gold'},
      strategies=[EarlyBird(), LastMinute(), Loyalty()])
```

## Expected Output

```text
6650.0
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m airline_pricing.pricing
ruff check .
black --check .
mypy src
pytest -q
```
