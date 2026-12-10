# T08-P03: Audit, Timestamp and Soft-Delete Mixins for Hospital Billing

## Problem

Build cooperative mixins `TimestampMixin`, `AuditMixin`, and `SoftDeleteMixin`
with a `Base` model, and combine them into
`Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)` where each `save()`
calls `super().save()` in Python's Method Resolution Order (MRO).

## Concepts Covered

- Cooperative multiple inheritance with `super()`
- Python C3 Method Resolution Order (`__mro__`)
- Mixin composition (`AuditMixin`, `TimestampMixin`, `SoftDeleteMixin`)
- Soft-delete lifecycle guards

## Sample Input

```python
inv = Invoice(invoice_id=77)
inv.save()
print([c.__name__ for c in Invoice.__mro__])
print(inv.log)
```

## Expected Output

```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m hospital_billing.models
ruff check .
black --check .
mypy src
pytest -q
```
