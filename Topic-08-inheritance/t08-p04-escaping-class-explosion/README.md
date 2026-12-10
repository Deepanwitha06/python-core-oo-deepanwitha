# T08-P04: Escaping Class Explosion: Alerts via Composition

## Problem

Implement an inheritance-based alerting hierarchy (`BaseAlert` plus 6 concrete
subclasses: `EmailAlert`, `SmsAlert`, `SlackAlert`, `UrgentEmailAlert`,
`UrgentSmsAlert`, `UrgentSlackAlert`), then refactor to composition via
`Alert(channel, priority)` so both satisfy the same test suite.

## Concepts Covered

- Why multi-axis inheritance causes class explosion ($C \times P$)
- Refactoring inheritance to composition ($C + P + 1$)
- Structural typing with `typing.Protocol`
- Safe refactoring backed by shared parameterized tests

## Sample Input

```python
Alert(channel=SmsChannel(), priority=Urgent()).send('Disk full')
Alert(channel=EmailChannel(), priority=Normal()).send('Weekly report')
```

## Expected Output

```text
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
```

## Design Trade-Off Note

- **Inheritance (`inheritance_alerts.py`)**: Every combination of channel and
  priority requires its own subclass (`3 channels x 2 priorities = 6` concrete
  subclasses). Adding 1 priority doubles the subclasses; adding 1 channel adds
  one class per priority.
- **Composition (`composition_alerts.py`)**: `Alert` delegates to independent
  `Channel` and `Priority` collaborators. Adding a new channel or priority
  requires only a single small class without touching existing combinations, at
  the minor cost of assembling `Alert(channel, priority)` at instantiation time.

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m alert_system.composition_alerts
ruff check .
black --check .
mypy src
pytest -q
```
