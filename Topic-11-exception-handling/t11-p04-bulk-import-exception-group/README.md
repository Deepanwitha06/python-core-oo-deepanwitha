# T11-P04: Bulk Customer Import with ExceptionGroup

## Problem

Validate a batch of customer records, collect all `ValueError` and `KeyError`
failures into a single `ExceptionGroup`, and handle them by exception type
using Python 3.11+ `except*` clauses.

> **Requires Python 3.11 or newer** for `ExceptionGroup` and `except*`.

## Concepts Covered

- Aggregating batch failures with `ExceptionGroup`
- Handling grouped exceptions by type with `except*`
- Partial batch reporting without failing fast on the first bad record

## Sample Input

```python
records = [{'id': 1, 'age': 30}, {'id': 2, 'age': -5},
           {'id': 3}, {'id': 4, 'age': 'x'}]
import_customers(records)
```

## Expected Output

```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ['id 3: missing age']
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m customer_import.importer
ruff check .
black --check .
mypy src
pytest -q
```
