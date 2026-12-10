# T07-P02: Employee Directory Record

## Problem

Build an `Employee(emp_id, name, dept, salary)` class for an HR directory that
implements `__str__` for user-facing display and `__repr__` for unambiguous
developer debugging output.

## Concepts Covered

- Special methods `__str__` and `__repr__`
- Formatting with `!r` conversion flags
- Validation in `__init__`

## Sample Input

```python
e = Employee(101, 'Asha', 'Engineering', 80000)
print(e)
print(repr(e))
```

## Expected Output

```text
Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m employee_directory.employee
ruff check .
black --check .
mypy src
pytest -q
```
