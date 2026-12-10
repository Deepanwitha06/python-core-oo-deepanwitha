# T07-P01: Savings Account Basics

## Problem

Build an `Account` class for a retail bank's mobile app that tracks `owner` and
`balance`, supports `deposit(amount)` and `withdraw(amount)`, and rejects
non-positive amounts and overdrafts with `ValueError`.

## Concepts Covered

- Class definition and `__init__`
- Encapsulation with private attributes (`_owner`, `_balance`)
- Read-only `@property` accessors
- Input validation and invariant protection with `ValueError`

## Sample Input

```python
acc = Account('Asha', 1000)
acc.deposit(500)
acc.withdraw(200)
print(acc.balance)
acc.withdraw(5000)
```

## Expected Output

```text
1300
ValueError: Insufficient balance
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m savings_account.account
ruff check .
black --check .
mypy src
pytest -q
```
