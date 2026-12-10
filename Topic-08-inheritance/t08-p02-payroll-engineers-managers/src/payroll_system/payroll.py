"""Employee payroll classes extending parent logic via super()."""

from __future__ import annotations

from typing import ClassVar


class Employee:
    """Represent a salaried employee."""

    def __init__(self, name: str, base_salary: float) -> None:
        """Initialize an employee with a name and non-negative base salary."""
        if not name or not name.strip():
            raise ValueError("Employee name must not be empty")
        if isinstance(base_salary, bool) or base_salary < 0:
            raise ValueError("Base salary must be non-negative")
        self.name = name.strip()
        self.base_salary = base_salary

    def monthly_pay(self) -> float:
        """Return the base monthly pay for the employee."""
        return self.base_salary


class Engineer(Employee):
    """Represent an engineer eligible for a percentage performance bonus."""

    def __init__(self, name: str, base_salary: float, bonus_pct: float = 0.0) -> None:
        """Initialize an engineer with a base salary and bonus percentage."""
        super().__init__(name, base_salary)
        if isinstance(bonus_pct, bool) or bonus_pct < 0:
            raise ValueError("Bonus percentage must be non-negative")
        self.bonus_pct = bonus_pct

    def monthly_pay(self) -> float:
        """Return monthly pay including the performance bonus."""
        base = super().monthly_pay()
        return base + (base * self.bonus_pct / 100)


class Manager(Employee):
    """Represent a manager receiving an allowance per direct report."""

    ALLOWANCE_PER_REPORT: ClassVar[int] = 2000

    def __init__(self, name: str, base_salary: float, team_size: int = 0) -> None:
        """Initialize a manager with a base salary and team size."""
        super().__init__(name, base_salary)
        if isinstance(team_size, bool) or team_size < 0:
            raise ValueError("Team size must be a non-negative integer")
        self.team_size = team_size

    def monthly_pay(self) -> float:
        """Return monthly pay including team management allowance."""
        return super().monthly_pay() + (self.team_size * self.ALLOWANCE_PER_REPORT)


def main() -> None:
    """Run the sample payroll scenario."""
    print(Engineer("Asha", 80000, bonus_pct=10).monthly_pay())
    print(Manager("Ravi", 100000, team_size=5).monthly_pay())


if __name__ == "__main__":
    main()
