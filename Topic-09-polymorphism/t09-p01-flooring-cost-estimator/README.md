# T09-P01: Flooring Cost Estimator for Mixed Room Shapes

## Problem

Create `Shape` with `area()` and subclasses `Rectangle`, `Circle`, and
`Triangle`, plus `estimate_cost(shapes, rate_per_sqm)` that computes per-shape
areas, total area, and tiling cost polymorphically without type checking.

## Concepts Covered

- Method overriding on a common interface
- Polymorphic iteration over heterogeneous objects
- Abstract base class (`Shape`)

## Sample Input

```python
shapes = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
estimate_cost(shapes, rate_per_sqm=50)
```

## Expected Output

```text
areas = [20.0, 12.57, 9.0]
total_area = 41.57
cost = 2078.32
```

## Setup, Run, and Test

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:PYTHONPATH = "src"
python -m flooring_estimator.estimator
ruff check .
black --check .
mypy src
pytest -q
```
