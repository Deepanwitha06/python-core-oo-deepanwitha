# T08-P02: Payroll for Engineers and Managers

## Problem

Create `Employee(name, base_salary)` with `monthly_pay()`, and subclasses
`Engineer(bonus_pct)` (percentage bonus on base salary) and
`Manager(team_size)` (Rs. 2,000 allowance per direct report), extending parent
behavior with `super()`.

## Concepts Covered

- Reusing parent initialization via `super().__init__`
- Extending parent methods via `super().monthly_pay()`
- Avoiding duplicated validation and state setup across subclasses

## Sample Input

```python
Engineer('Asha', 80000, bonus_pct=10).monthly_pay()
Manager('Ravi', 100000, team_size=5).monthly_pay()
```

## Expected Output

```text
88000.0
110000
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m payroll_system.payroll
ruff check .
black --check .
mypy src
pytest -q
```
