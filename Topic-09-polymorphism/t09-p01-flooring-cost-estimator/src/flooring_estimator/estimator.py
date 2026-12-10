"""Polymorphic room-shape area and flooring cost estimator."""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from collections.abc import Iterable
from typing import NamedTuple


def _validate_positive(value: float, label: str) -> float:
    """Validate that a geometric dimension is a positive number."""
    if isinstance(value, bool) or value <= 0:
        raise ValueError(f"{label} must be positive")
    return float(value)


class Shape(ABC):
    """Abstract base shape defining the area contract."""

    @abstractmethod
    def area(self) -> float:
        """Return the area of the shape in square meters."""


class Rectangle(Shape):
    """Rectangular room section."""

    def __init__(self, width: float, height: float) -> None:
        """Initialize a rectangle with positive width and height."""
        self.width = _validate_positive(width, "Width")
        self.height = _validate_positive(height, "Height")

    def area(self) -> float:
        """Return width multiplied by height."""
        return self.width * self.height


class Circle(Shape):
    """Circular alcove room section."""

    def __init__(self, radius: float) -> None:
        """Initialize a circle with a positive radius."""
        self.radius = _validate_positive(radius, "Radius")

    def area(self) -> float:
        """Return pi * radius^2."""
        return math.pi * (self.radius**2)


class Triangle(Shape):
    """Triangular corner nook room section."""

    def __init__(self, base: float, height: float) -> None:
        """Initialize a triangle with positive base and height."""
        self.base = _validate_positive(base, "Base")
        self.height = _validate_positive(height, "Height")

    def area(self) -> float:
        """Return 0.5 * base * height."""
        return 0.5 * self.base * self.height


class CostEstimate(NamedTuple):
    """Rounded per-shape areas, total area, and flooring cost."""

    areas: list[float]
    total_area: float
    cost: float


def estimate_cost(shapes: Iterable[Shape], rate_per_sqm: float) -> CostEstimate:
    """Compute per-shape areas, total area, and total tiling cost polymorphically."""
    if isinstance(rate_per_sqm, bool) or rate_per_sqm < 0:
        raise ValueError("Rate per square meter must be non-negative")

    raw_areas = [shape.area() for shape in shapes]
    areas = [round(area_val, 2) for area_val in raw_areas]
    raw_total = sum(raw_areas)
    total_area = round(raw_total, 2)
    cost = round(raw_total * rate_per_sqm, 2)
    return CostEstimate(areas=areas, total_area=total_area, cost=cost)


def main() -> None:
    """Run the sample flooring cost estimator scenario."""
    shapes: list[Shape] = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
    result = estimate_cost(shapes, rate_per_sqm=50)
    print(f"areas = {result.areas}")
    print(f"total_area = {result.total_area}")
    print(f"cost = {result.cost}")


if __name__ == "__main__":
    main()
