# T12-P01: Table-Driven Tests for a Coupon Engine

## Problem

Implement `apply_coupon(total, code)` (`SAVE10` gives 10% off, `FLAT200` gives
200 off clamped at 0.0, any unknown code raises `InvalidCouponError`) and
verify normal, boundary, and failure cases with `@pytest.mark.parametrize`.

## Concepts Covered

- `@pytest.mark.parametrize` for table-driven testing
- `pytest.raises` for exception assertions
- Boundary-value testing (`FLAT200` exceeding total)

## Sample Input

```text
(1000, 'SAVE10'), (1000, 'FLAT200'), (150, 'FLAT200'), (1000, 'BAD')
```

## Expected Output

```text
900.0
800.0
0.0
InvalidCouponError
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m coupon_engine.coupon
ruff check .
black --check .
mypy src
pytest -q
```
