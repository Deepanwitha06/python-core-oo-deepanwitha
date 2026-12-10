# T11-P01: ATM Withdrawal Flow

## Problem

Write `atm_withdraw(balance, user_input)` using `try/except/else` to handle
non-numeric/invalid input and insufficient funds gracefully without crashing.

## Concepts Covered

- Specific exception handling (no bare `except`)
- `try / except / else` control flow
- Custom exception specialization (`InsufficientFundsError`)

## Sample Input

```python
atm_withdraw(2000, '500')
atm_withdraw(2000, 'abc')
atm_withdraw(2000, '2500')
```

## Expected Output

```text
Dispensed 500. Balance: 1500
Please enter a valid number
Insufficient funds. Balance: 2000
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m atm_withdrawal.atm
ruff check .
black --check .
mypy src
pytest -q
```
