# T11-P02: Safe CSV Upload Processing with Clean-up

## Problem

Process a payments CSV file (`id,amount`), continue past row-level failures
by collecting `(line_number, message)` pairs using a custom `InvalidAmountError`,
and guarantee file closing and lock-file removal using `with` and `try/finally`.

## Concepts Covered

- Partial-failure row collection
- Resource safety via `with` context managers
- Guaranteed cleanup in `try / finally`
- Custom domain exception (`InvalidAmountError`)

## Sample Input

```csv
id,amount
1,100
2,abc
3,300
```

## Expected Output

```text
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400}
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m csv_upload.processor
ruff check .
black --check .
mypy src
pytest -q
```
