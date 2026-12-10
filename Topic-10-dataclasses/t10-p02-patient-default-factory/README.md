# T10-P02: Patient Record with Safe Defaults

## Problem

Create a `Patient(name, age, allergies)` dataclass where `allergies` defaults to
an empty list via `field(default_factory=list)` so patient instances never share
a mutable default list.

## Concepts Covered

- The mutable default argument trap
- `dataclasses.field(default_factory=list)`
- Validation in `__post_init__`

## Sample Input

```python
p1 = Patient('Asha', 34)
p1.allergies.append('penicillin')
p2 = Patient('Ravi', 41)
print(p1)
print(p2.allergies)
```

## Expected Output

```text
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m patient_records.patient
ruff check .
black --check .
mypy src
pytest -q
```
