# T10-P03: Order with Validated Line Items

## Problem

Create `LineItem(sku, qty, unit_price)` and `Order(order_id, items)` dataclasses
where `__post_init__` validates that `qty` is positive and `unit_price` is
non-negative, and `Order.total` is a computed property.

## Concepts Covered

- Validation in `__post_init__`
- Computed properties on dataclasses
- Safe mutable defaults with `field(default_factory=list)`

## Sample Input

```python
Order('O1', [LineItem('P1', 2, 499.0), LineItem('P2', 1, 150.0)]).total
Order('O2', [LineItem('P2', 0, 150.0)])
```

## Expected Output

```text
1148.0
ValueError: qty must be positive for sku P2
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m order_validation.order
ruff check .
black --check .
mypy src
pytest -q
```
