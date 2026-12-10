"""Tests for the flooring cost estimator."""

import pytest

from flooring_estimator.estimator import (
    Circle,
    Rectangle,
    Shape,
    Triangle,
    estimate_cost,
)


def test_sample_flooring_cost_estimate() -> None:
    shapes: list[Shape] = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
    result = estimate_cost(shapes, rate_per_sqm=50)
    assert result.areas == [20.0, 12.57, 9.0]
    assert result.total_area == 41.57
    assert result.cost == 2078.32


def test_empty_shapes_returns_zeros() -> None:
    result = estimate_cost([], rate_per_sqm=50)
    assert result.areas == []
    assert result.total_area == 0.0
    assert result.cost == 0.0


def test_custom_shape_subclass_works_without_type_checks() -> None:
    class Square(Shape):
        def __init__(self, side: float) -> None:
            self.side = side

        def area(self) -> float:
            return float(self.side * self.side)

    result = estimate_cost([Square(4)], rate_per_sqm=100)
    assert result.areas == [16.0]
    assert result.total_area == 16.0
    assert result.cost == 1600.0


def test_abstract_shape_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        Shape()  # type: ignore[abstract]


def test_rejects_invalid_dimensions_and_negative_rate() -> None:
    with pytest.raises(ValueError):
        Rectangle(0, 4)
    with pytest.raises(ValueError):
        Circle(-2)
    with pytest.raises(ValueError):
        Triangle(6, 0)
    with pytest.raises(ValueError):
        estimate_cost([Rectangle(2, 3)], rate_per_sqm=-10)
