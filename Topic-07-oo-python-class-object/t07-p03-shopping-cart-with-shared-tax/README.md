# T07-P03: Shopping Cart with Shared Tax Configuration

## Problem

Build a `Cart` class with a class-level `TAX_RATE = 0.18`, per-instance `items`
list, `add_item(name, price, qty)`, `@classmethod from_items(items)`,
`@staticmethod format_money(value)`, and computed properties `subtotal`, `tax`,
and `total`.

## Concepts Covered

- Class attributes vs instance attributes
- `@classmethod` factory constructor
- `@staticmethod` helper method
- Computed `@property` attributes
- Input validation

## Sample Input

```python
cart = Cart.from_items([('Pen', 10, 5), ('Notebook', 50, 2)])
print(cart.subtotal, cart.tax, cart.total)
```

## Expected Output

```text
150 27.0 177.0
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m shopping_cart.cart
ruff check .
black --check .
mypy src
pytest -q
```
