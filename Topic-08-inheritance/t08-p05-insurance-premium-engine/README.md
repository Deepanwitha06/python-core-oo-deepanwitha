# T08-P05: Insurance Premium Engine with Template Method

## Problem

Create an abstract `Policy` class with a concrete `premium()` template method
calling `base_premium()`, `risk_loading()`, and `discounts()`. Implement
`HealthPolicy` and `MotorPolicy` with product-specific calculations.

## Concepts Covered

- Abstract Base Classes (`abc.ABC` and `@abstractmethod`)
- Template Method design pattern
- Fixed calculation workflow with customizable steps

## Sample Input

```python
HealthPolicy(age=45, sum_insured=500000, smoker=True).premium()
MotorPolicy(idv=600000, ncb_pct=20).premium()
```

## Expected Output

```text
7500.0
14400.0
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m insurance_premium.policy
ruff check .
black --check .
mypy src
pytest -q
```
