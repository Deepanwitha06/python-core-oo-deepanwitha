# T10-P05: Event-Sourced Account with Typed Events

## Problem

Create frozen, slotted, keyword-only dataclasses `Deposited` and `Withdrawn`,
implement `to_dict` and `from_dict` using a type registry (raising
`UnknownEventError` for unknown types), and implement `replay(events) -> int`
to derive the account balance.

## Concepts Covered

- `@dataclass(frozen=True, slots=True, kw_only=True)`
- Event sourcing and balance reconstruction via `replay`
- Registry-driven round-trip serialization (`to_dict`, `from_dict`)

## Sample Input

```python
events = [Deposited(account_id='A1', amount=500), Withdrawn(account_id='A1', amount=200)]
print(replay(events))
print([to_dict(e) for e in events])
```

## Expected Output

```text
300
[{'type': 'Deposited', 'account_id': 'A1', 'amount': 500},
 {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m event_sourcing.events
ruff check .
black --check .
mypy src
pytest -q
```
