# T12-P03: Testing a Payment Service with a Mocked Gateway

## Problem

Implement `PaymentService(gateway).pay(amount, token)` returning `'PAID'` on
success, retrying up to 3 times on `GatewayTimeout`, and returning `'FAILED'`
afterwards. Test it with `unittest.mock.Mock`, assert call arguments/counts,
and block network sockets in tests.

## Concepts Covered

- Isolating external systems with `unittest.mock.Mock`
- Simulating transient failures with `side_effect`
- Verifying interactions via `assert_called_once_with` and `assert_has_calls`
- Disabling network sockets in unit tests with an `autouse` fixture

## Sample Input

```python
gateway.charge.return_value = {'status': 'ok'}
service.pay(500, 'tok_123')
gateway.charge.side_effect = GatewayTimeout
service.pay(500, 'tok_123')
```

## Expected Output

```text
'PAID'    # gateway.charge called once with (500, 'tok_123')
'FAILED'  # gateway.charge called 3 times
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m payment_service.service
ruff check .
black --check .
mypy src
pytest -q
```
