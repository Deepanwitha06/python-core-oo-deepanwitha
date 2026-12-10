"""Employee record class with human-readable and developer representations."""

from __future__ import annotations


class Employee:
    """Represent an employee directory record."""

    def __init__(self, emp_id: int, name: str, dept: str, salary: float) -> None:
        """Initialize an employee record with validated fields."""
        if isinstance(emp_id, bool) or emp_id <= 0:
            raise ValueError("Employee ID must be a positive integer")
        if not name or not name.strip():
            raise ValueError("Employee name must not be empty")
        if not dept or not dept.strip():
            raise ValueError("Department must not be empty")
        if isinstance(salary, bool) or salary < 0:
            raise ValueError("Salary must be non-negative")

        self.emp_id = emp_id
        self.name = name.strip()
        self.dept = dept.strip()
        self.salary: float = salary

    def __str__(self) -> str:
        """Return a readable employee summary for end users."""
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self) -> str:
        """Return an unambiguous representation for debugging."""
        return (
            f"Employee(emp_id={self.emp_id!r}, name={self.name!r}, "
            f"dept={self.dept!r}, salary={self.salary!r})"
        )


def main() -> None:
    """Run the sample employee directory scenario."""
    e = Employee(101, "Asha", "Engineering", 80000)
    print(e)
    print(repr(e))


if __name__ == "__main__":
    main()
