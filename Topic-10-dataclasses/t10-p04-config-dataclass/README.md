# T10-P04: Application Configuration Loader

## Problem

Create a `Config(host='localhost', port=8080, debug=False, tags=[])` dataclass
with `from_dict` (ignoring unknown keys while logging a warning), `to_json()`
using `asdict`, and updated copies via `dataclasses.replace`.

## Concepts Covered

- Safe deserialization with `dataclasses.fields`
- Serialization with `dataclasses.asdict`
- Non-mutating copies with `dataclasses.replace`
- Warning logging for forward-compatible config schemas

## Sample Input

```python
text = '{"host": "prod.db", "port": 5432, "extra": 1}'
cfg = Config.from_dict(json.loads(text))
print(cfg)
print(replace(cfg, debug=True).debug)
```

## Expected Output

```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
True
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m config_loader.config
ruff check .
black --check .
mypy src
pytest -q
```
