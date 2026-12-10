# T11-P05: Order Fulfillment with Rollback of Completed Steps

## Problem

Implement a Saga runner where each step defines an `action` and a `compensate`
rollback. When any step fails, completed steps are compensated in reverse
order, and compensation failures are logged without stopping remaining rollbacks.

## Concepts Covered

- Saga pattern and compensating transactions
- Reverse-order rollback of completed steps
- Fault-tolerant compensation loops

## Sample Input

```python
steps = [('reserve_stock', ok), ('charge_card', ok), ('create_shipment', fail)]
run_saga(steps)
```

## Expected Output

```text
['reserve_stock:ok', 'charge_card:ok', 'create_shipment:FAILED',
 'refund:ok', 'release_stock:ok']
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m saga_runner.saga
ruff check .
black --check .
mypy src
pytest -q
```
