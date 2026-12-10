"""Tests for the employee directory record."""

import pytest

from employee_directory.employee import Employee


def test_sample_str_and_repr() -> None:
    e = Employee(101, "Asha", "Engineering", 80000)
    assert str(e) == "Asha (101) - Engineering"
    assert repr(e) == (
        "Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)"
    )


def test_repr_inside_container_uses_repr() -> None:
    employees = [
        Employee(101, "Asha", "Engineering", 80000),
        Employee(102, "Ravi", "Finance", 65000.5),
    ]
    rendered = str(employees)
    assert (
        "Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)"
        in rendered
    )
    assert (
        "Employee(emp_id=102, name='Ravi', dept='Finance', salary=65000.5)" in rendered
    )


def test_trims_whitespace_on_text_fields() -> None:
    e = Employee(103, "  Meena  ", "  HR  ", 0)
    assert str(e) == "Meena (103) - HR"
    assert e.salary == 0


def test_rejects_invalid_emp_id() -> None:
    with pytest.raises(ValueError):
        Employee(0, "Asha", "Engineering", 80000)
    with pytest.raises(ValueError):
        Employee(-5, "Asha", "Engineering", 80000)


def test_rejects_empty_text_or_negative_salary() -> None:
    with pytest.raises(ValueError):
        Employee(101, "", "Engineering", 80000)
    with pytest.raises(ValueError):
        Employee(101, "Asha", "   ", 80000)
    with pytest.raises(ValueError):
        Employee(101, "Asha", "Engineering", -100)
