# T09-P03: Report Exporters Using ABC and a Factory

## Problem

Define an abstract `Exporter` base class with `export(rows) -> str`, concrete
`CsvExporter`, `JsonExporter`, and `HtmlExporter` implementations, and a
`get_exporter(extension)` factory that raises `UnsupportedFormatError` for
unknown formats.

## Concepts Covered

- Abstract Base Classes (`abc.ABC` and `@abstractmethod`)
- Factory function decoupling callers from concrete classes
- Custom exception handling (`UnsupportedFormatError`)

## Sample Input

```python
rows = [{'id': 1, 'name': 'Asha'}, {'id': 2, 'name': 'Ravi'}]
get_exporter('csv').export(rows)
get_exporter('json').export(rows)
get_exporter('pdf')
```

## Expected Output

```text
id,name
1,Asha
2,Ravi
[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m report_exporters.exporters
ruff check .
black --check .
mypy src
pytest -q
```
