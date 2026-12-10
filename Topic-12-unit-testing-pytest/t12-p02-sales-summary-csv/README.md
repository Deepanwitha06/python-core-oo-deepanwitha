# T12-P02: Fixtures and Temporary Files for a Sales Report

## Problem

Write `write_summary(sales, path)` to aggregate sales totals by region and
write a region-sorted CSV file, tested with a `sales_data` fixture and pytest's
built-in `tmp_path` fixture so tests are isolated and order-independent.

## Concepts Covered

- Custom pytest fixtures (`sales_data`)
- Temporary filesystem isolation with `tmp_path`
- Order-independent, repeatable tests

## Sample Input

```python
sales = [{'region': 'South', 'amount': 100}, {'region': 'North', 'amount': 150},
         {'region': 'North', 'amount': 100}]
```

## Expected Output (file contents)

```csv
region,total
North,250
South,100
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m sales_report.report
ruff check .
black --check .
mypy src
pytest -q
```
