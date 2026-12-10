# T11-P03: Consistent API Error Responses

## Problem

Build an `AppError` exception hierarchy (`UserNotFound` with HTTP 404,
`ServiceUnavailable` with HTTP 503), wrap low-level `TimeoutError` failures
using `raise ServiceUnavailable(...) from exc`, log internal causes, and map all
exceptions to `(status, body)` via `to_response(exc)` without leaking internal
details.

## Concepts Covered

- Custom exception hierarchy (`AppError` base class)
- Explicit exception chaining (`raise ... from exc`)
- Server-side cause logging vs sanitized client responses

## Sample Input

```python
to_response(UserNotFound(42))
to_response(ServiceUnavailable('orders'))   # raised from TimeoutError
to_response(ValueError('db password is x'))
```

## Expected Output

```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m api_errors.errors
ruff check .
black --check .
mypy src
pytest -q
```
