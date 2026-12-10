# T08-P01: Vehicle Rental Pricing

## Problem

Create a base `Vehicle(name, daily_rate)` class with `rent_cost(days)` and
subclasses `Car` (daily rate 2000 plus 300 per day insurance) and `Bike` (daily
rate 500).

## Concepts Covered

- Base and derived classes
- Constructor reuse with `super().__init__`
- Method overriding and extending parent behavior via `super().rent_cost(days)`

## Sample Input

```python
Car('Swift').rent_cost(3)
Bike('Splendor').rent_cost(3)
```

## Expected Output

```text
6900
1500
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m vehicle_rental.rental
ruff check .
black --check .
mypy src
pytest -q
```
