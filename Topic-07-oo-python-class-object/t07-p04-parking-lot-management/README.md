# T07-P04: Parking Lot Management

## Problem

Build a `ParkingLot(capacity)` class that issues sequentially increasing ticket
IDs via `park(plate)`, calculates hourly fees (Rs. 30/hour) via
`leave(ticket_id, hours)`, exposes a read-only `available_slots` property, and
raises `LotFullError` or `InvalidTicketError` on invalid state transitions.

## Concepts Covered

- Stateful object design and encapsulated invariants
- Custom domain exceptions (`LotFullError`, `InvalidTicketError`)
- Read-only `@property`
- Input and state validation

## Sample Input

```python
lot = ParkingLot(2)
lot.park('TN01AB1234')
lot.park('TN02CD5678')
lot.park('TN03EF9999')
lot.leave(1, hours=3)
print(lot.available_slots)
```

## Expected Output

```text
1
2
LotFullError: No free slots
90
1
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m parking_lot.lot
ruff check .
black --check .
mypy src
pytest -q
```
