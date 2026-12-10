# T10-P01: Retail Product Catalog Records

## Problem

Create `@dataclass(frozen=True) Product(sku, name, price)`, sort a list of
products by price, and demonstrate that mutating a field raises
`FrozenInstanceError`.

## Concepts Covered

- `@dataclass(frozen=True)` for immutable DTOs
- Sorting dataclasses with `sorted(..., key=...)`
- Post-init validation and hashability

## Sample Input

```python
items = [Product('P3', 'Mouse', 499), Product('P1', 'Keyboard', 1299),
         Product('P2', 'Cable', 99)]
[p.name for p in sorted(items, key=lambda p: p.price)]
items[0].price = 1
```

## Expected Output

```text
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m product_catalog.product
ruff check .
black --check .
mypy src
pytest -q
```
