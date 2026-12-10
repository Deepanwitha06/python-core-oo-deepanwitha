# T09-P02: Checkout with Card, UPI and Wallet

## Problem

Implement `CardPayment`, `UpiPayment`, and `WalletPayment` with `pay(amount) -> str`
and a duck-typed `checkout(methods, amount)` function that requires no shared
base class and no modification when new payment methods are added.

## Concepts Covered

- Duck typing and `typing.Protocol`
- Open-Closed Principle
- Independent domain behavior behind a uniform method signature

## Sample Input

```python
methods = [CardPayment('1234'), UpiPayment('asha@upi'), WalletPayment(balance=700)]
checkout(methods, 500)
```

## Expected Output

```text
['Card ****1234 charged 500.00 (fee 10.00)',
 'UPI asha@upi paid 500.00 (fee 0.00)',
 'Wallet debited 500.00 (balance left 200.00)']
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m checkout_payments.payments
ruff check .
black --check .
mypy src
pytest -q
```
