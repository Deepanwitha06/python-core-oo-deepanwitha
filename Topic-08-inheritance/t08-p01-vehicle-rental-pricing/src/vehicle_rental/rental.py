"""Vehicle rental pricing classes demonstrating basic inheritance."""

from __future__ import annotations

from typing import ClassVar


class Vehicle:
    """Represent a rentable vehicle with a daily base rate."""

    def __init__(self, name: str, daily_rate: float) -> None:
        """Initialize a vehicle with a name and positive daily rate."""
        if not name or not name.strip():
            raise ValueError("Vehicle name must not be empty")
        if isinstance(daily_rate, bool) or daily_rate <= 0:
            raise ValueError("Daily rate must be positive")
        self.name = name.strip()
        self.daily_rate = daily_rate

    def rent_cost(self, days: int) -> float:
        """Return total base rental cost for the given number of days."""
        if isinstance(days, bool) or days <= 0:
            raise ValueError("Rental days must be a positive integer")
        return self.daily_rate * days


class Car(Vehicle):
    """Represent a rental car with mandatory daily insurance."""

    DEFAULT_DAILY_RATE: ClassVar[int] = 2000
    INSURANCE_PER_DAY: ClassVar[int] = 300

    def __init__(
        self,
        name: str,
        daily_rate: float = DEFAULT_DAILY_RATE,
        insurance_per_day: float = INSURANCE_PER_DAY,
    ) -> None:
        """Initialize a car with its daily rate and mandatory daily insurance."""
        super().__init__(name, daily_rate)
        if isinstance(insurance_per_day, bool) or insurance_per_day < 0:
            raise ValueError("Insurance per day must be non-negative")
        self.insurance_per_day = insurance_per_day

    def rent_cost(self, days: int) -> float:
        """Return total rental cost including daily car insurance."""
        return super().rent_cost(days) + self.insurance_per_day * days


class Bike(Vehicle):
    """Represent a rental bike with no additional insurance surcharge."""

    DEFAULT_DAILY_RATE: ClassVar[int] = 500

    def __init__(self, name: str, daily_rate: float = DEFAULT_DAILY_RATE) -> None:
        """Initialize a bike with its default or custom daily rate."""
        super().__init__(name, daily_rate)


def main() -> None:
    """Run the sample vehicle rental pricing scenario."""
    print(Car("Swift").rent_cost(3))
    print(Bike("Splendor").rent_cost(3))


if __name__ == "__main__":
    main()
